"""Refresh the dedicated customer_churn snapshot in one InnoDB transaction."""
import argparse
from getpass import getpass
import os

import mysql.connector

from validation import COLUMNS, read_clean, require, validate


def refresh(connection, df, batch_size=500):
    """Caller supplies a fresh connection. Any failed batch rolls back the full refresh."""
    validate(df)
    require(batch_size > 0, "Batch size must be positive")
    records = df.astype(object).where(df.notna(), None)
    columns = ", ".join(f"`{col}`" for col in COLUMNS)
    placeholders = ", ".join(["%s"] * len(COLUMNS))
    query = f"INSERT INTO customer_churn ({columns}) VALUES ({placeholders})"
    connection.start_transaction()
    try:
        with connection.cursor() as cursor:
            cursor.execute("""SELECT ENGINE FROM information_schema.tables
                              WHERE table_schema = DATABASE() AND table_name = 'customer_churn'""")
            require(cursor.fetchone() == ("InnoDB",), "Run sql/01_database_setup.sql first")
            # DELETE is transactional. TRUNCATE would implicitly commit.
            cursor.execute("DELETE FROM customer_churn")
            for start in range(0, len(df), batch_size):
                batch = records.iloc[start:start + batch_size]
                cursor.executemany(query, list(batch.itertuples(index=False, name=None)))
            cursor.execute("SELECT COUNT(*), SUM(churn) FROM customer_churn")
            require(cursor.fetchone() == (len(df), int(df.churn.sum())), "Counts disagree")
        connection.commit()
    except Exception:
        connection.rollback()
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", default=3306, type=int)
    parser.add_argument("--user", default="root")
    parser.add_argument("--database", default="customer_churn_analytics")
    args = parser.parse_args()
    df = read_clean()
    password = os.environ.get("CHURN_DB_PASSWORD") or getpass("MySQL password: ")
    with mysql.connector.connect(**vars(args), password=password, autocommit=False) as conn:
        refresh(conn, df)
    print(f"Refreshed {len(df):,} customers, {df.churn.sum():,} churned.")


if __name__ == "__main__":
    main()
