"""
Database Import Script for Customer Churn Analytics

Loads the cleaned e-commerce churn dataset ('data/cleaned/customer_churn_cleaned.csv')
into a local MySQL database table ('customer_churn_analytics.customer_churn').

Usage:
    python python/import_to_mysql.py
"""

from pathlib import Path
import pandas as pd
import mysql.connector
from getpass import getpass


def main():
    # Resolve repository root directory
    base_dir = Path(__file__).resolve().parent.parent
    csv_path = base_dir / "data" / "cleaned" / "customer_churn_cleaned.csv"

    if not csv_path.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found at expected path: {csv_path}\n"
            "Please run the data cleaning notebook first."
        )

    print(f"Loading CSV dataset from: {csv_path}")
    df = pd.read_csv(csv_path)

    print(f"Dataset loaded successfully: {len(df):,} rows, {len(df.columns)} columns.")

    # Convert NaN values to Python None (maps to SQL NULL)
    df = df.astype(object)
    df = df.where(pd.notna(df), None)
    print("Missing values converted to SQL NULL representation.")

    # Prompt for database credentials securely
    db_host = input("Enter MySQL host [default: localhost]: ").strip() or "localhost"
    db_user = input("Enter MySQL user [default: root]: ").strip() or "root"
    db_name = input("Enter MySQL database [default: customer_churn_analytics]: ").strip() or "customer_churn_analytics"
    password = getpass("Enter MySQL password: ")

    # Connect to MySQL
    print(f"\nConnecting to MySQL database '{db_name}' at {db_host}...")
    connection = mysql.connector.connect(
        host=db_host,
        user=db_user,
        password=password,
        database=db_name
    )
    cursor = connection.cursor()
    print("Database connection established successfully.")

    # Prepare SQL INSERT statement
    columns = list(df.columns)
    column_names = ", ".join(f"`{col}`" for col in columns)
    placeholders = ", ".join(["%s"] * len(columns))

    insert_query = f"""
    INSERT INTO customer_churn ({column_names})
    VALUES ({placeholders})
    """

    # Format dataframe rows into tuples, converting numpy types to native Python
    records = []
    for row in df.itertuples(index=False, name=None):
        cleaned_row = []
        for value in row:
            if hasattr(value, "item"):
                value = value.item()
            cleaned_row.append(value)
        records.append(tuple(cleaned_row))

    # Execute batch insertion
    batch_size = 500
    total_records = len(records)
    print(f"Starting batch insert of {total_records:,} records (batch size: {batch_size})...")

    try:
        for start_idx in range(0, total_records, batch_size):
            batch = records[start_idx : start_idx + batch_size]
            cursor.executemany(insert_query, batch)
            connection.commit()

            end_idx = min(start_idx + batch_size, total_records)
            print(f"Progress: {end_idx:,} / {total_records:,} rows inserted.")

        print("\nAll records imported successfully into table 'customer_churn'.")

    except Exception as err:
        connection.rollback()
        print("\nImport transaction failed. Rolled back changes.")
        print("Error details:", err)
        raise

    finally:
        cursor.close()
        connection.close()
        print("Database connection closed.")


if __name__ == "__main__":
    main()