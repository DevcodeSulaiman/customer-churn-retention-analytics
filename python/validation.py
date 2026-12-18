"""Data contracts shared by the notebook, MySQL loader and benchmark."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data/cleaned/customer_churn_cleaned.csv"
SOURCE = """customer_id churn tenure_months preferred_login_device city_tier
warehouse_to_home_km preferred_payment_mode gender hours_spent_on_app
devices_registered preferred_order_category satisfaction_score marital_status
number_of_addresses complaint_flag order_amount_hike_pct coupons_used order_count
days_since_last_order cashback_amount""".split()
COLUMNS = SOURCE + """tenure_missing recency_missing order_count_missing data_quality_flag
tenure_bucket order_frequency_segment recency_segment satisfaction_segment
high_order_frequency recent_purchase high_app_engagement dissatisfied_complainer
retention_segment""".split()
SEGMENTS = ["1. New + Complaint", "2. New + No Complaint",
            "3. Established + Complaint", "4. Other"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_source(df):
    require(list(df) == SOURCE and len(df) > 0, "Unexpected or empty source schema")
    ids = df.customer_id
    require(ids.is_unique and ids.notna().all(), "Missing or duplicate customer_id")
    for field in ("complaint_flag", "churn"):
        require(df[field].isin([0, 1]).all(), f"Invalid {field}")
    require(df.satisfaction_score.isin(range(1, 6)).all(), "Invalid satisfaction score")
    for field in ("customer_id", "tenure_months", "order_count", "days_since_last_order",
                  "warehouse_to_home_km", "hours_spent_on_app", "number_of_addresses",
                  "coupons_used", "devices_registered"):
        values = pd.to_numeric(df[field].dropna(), errors="raise")
        minimum = 1 if field in ("order_count", "customer_id") else 0
        require(values.between(minimum, 2147483647).all(), f"Invalid {field}")
        if field not in ("warehouse_to_home_km", "hours_spent_on_app"):
            require((values % 1 == 0).all(), f"Fractional {field}")


def validate(df):
    require(list(df) == COLUMNS, "CSV columns do not match the import schema")
    validate_source(df[SOURCE])
    for field, flag, bucket in [
        ("tenure_months", "tenure_missing", "tenure_bucket"),
        ("days_since_last_order", "recency_missing", "recency_segment"),
        ("order_count", "order_count_missing", "order_frequency_segment"),
    ]:
        missing = df[field].isna()
        require((missing == df[flag]).all() and missing.equals(df[bucket].isna()),
                f"Inconsistent missing values for {field}")
    new = df.tenure_months.le(3)
    complaint = df.complaint_flag.eq(1)
    expected = pd.Series(SEGMENTS[3], index=df.index)
    expected.loc[new & complaint] = SEGMENTS[0]
    expected.loc[new & ~complaint] = SEGMENTS[1]
    expected.loc[df.tenure_months.ge(4) & complaint] = SEGMENTS[2]
    require(df.retention_segment.eq(expected).all() and df.retention_segment.notna().all(),
            "Invalid retention segment")
    for field in COLUMNS[28:32] + ["data_quality_flag"]:
        require(df[field].dropna().isin([0, 1]).all(), f"Invalid {field}")


def read_clean(path=CSV):
    df = pd.read_csv(path)
    validate(df)
    return df
