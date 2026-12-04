"""
Reusable cleaning functions for the Indian E-Commerce EDA capstone.
Import from notebooks with: from data_cleaning import clean_transactions
"""
from pathlib import Path
import numpy as np
import pandas as pd

DATE_COLS = ["transaction_date", "delivery_date", "return_date"]
NUMERIC_COLS = [
    "user_id", "product_price", "discount_percent", "final_price", "quantity",
    "delivery_days", "return_flag", "seller_rating", "customer_rating",
    "gst_amount", "shipping_cost", "refund_amount", "session_duration_min",
    "has_reviews"
]
CATEGORY_COLS = [
    "product_category", "sub_category", "payment_mode", "order_status",
    "return_reason", "buyer_state", "seller_state", "customer_segment",
    "device_type", "browser_type"
]
STATE_MAP = {"Mh":"MH","Dl":"DL","Ka":"KA","Tn":"TN","Gj":"GJ","Ap":"AP",
             "Up":"UP","Wb":"WB","Hr":"HR","Pn":"PN","Rj":"RJ","Mp":"MP"}

def parse_mixed_dates(series):
    """Parse supported mixed date strings; unparseable values become NaT."""
    try:
        return pd.to_datetime(series, errors="coerce", format="mixed", dayfirst=True)
    except TypeError:
        return pd.to_datetime(series, errors="coerce", dayfirst=True)

def clean_transactions(data, deduplicate=True):
    """
    Clean a DataFrame and return (cleaned_dataframe, cleaning_log_dataframe).
    Missing delivery dates are retained; anomalies are flagged rather than dropped.
    """
    df = data.copy()
    log = []
    initial_rows = len(df)

    for col in df.select_dtypes(include=["object", "string"]).columns:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})

    for col in CATEGORY_COLS:
        if col in df:
            df[col] = df[col].str.title()

    for col in ["buyer_state", "seller_state"]:
        if col in df:
            df[col] = df[col].replace(STATE_MAP)

    if deduplicate and "transaction_id" in df:
        before = len(df)
        df = df.drop_duplicates(subset=["transaction_id"], keep="first").copy()
        log.append({"step":"Deduplicate transaction_id","before":before,
                    "after":len(df),"affected":before-len(df),
                    "decision":"Kept first record per transaction_id."})

    for col in DATE_COLS:
        if col in df:
            df[col] = parse_mixed_dates(df[col])

    for col in NUMERIC_COLS:
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if "has_reviews" in df:
        df["has_reviews"] = df["has_reviews"].astype("string").str.lower().map(
            {"yes":1, "no":0, "true":1, "false":0, "1":1, "0":0}
        )
    if "loyalty_member" in df:
        df["loyalty_member"] = df["loyalty_member"].astype("string").str.lower().map(
            {"yes":"Yes", "no":"No"}
        )

    if "discount_percent" in df:
        df["flag_invalid_discount"] = ~df["discount_percent"].between(0,100)
    if "shipping_cost" in df:
        df["flag_negative_shipping"] = df["shipping_cost"] < 0
    if "session_duration_min" in df:
        df["flag_extreme_session"] = df["session_duration_min"] > 600
    if {"delivery_date","transaction_date"}.issubset(df.columns):
        df["flag_delivery_before_order"] = (
            df["delivery_date"].notna() & df["transaction_date"].notna() &
            (df["delivery_date"] < df["transaction_date"])
        )
        df["delivery_days_calculated"] = (
            df["delivery_date"] - df["transaction_date"]
        ).dt.days
    if {"return_flag","return_reason","return_date"}.issubset(df.columns):
        df["flag_return_metadata_mismatch"] = (
            (df["return_flag"] == 0) &
            (df["return_reason"].notna() | df["return_date"].notna())
        )

    if {"product_price","discount_percent","final_price"}.issubset(df.columns):
        expected = df["product_price"] * (1 - df["discount_percent"]/100)
        valid = df["product_price"].notna() & df["discount_percent"].between(0,100)
        mismatch = valid & df["final_price"].notna() & ~np.isclose(
            df["final_price"], expected, rtol=0.01, atol=1.0
        )
        df["flag_final_price_mismatch"] = mismatch
        df["final_price_clean"] = df["final_price"]
        recalc = valid & (df["final_price_clean"].isna() | mismatch)
        df.loc[recalc, "final_price_clean"] = expected.loc[recalc]

    if {"final_price_clean","quantity"}.issubset(df.columns):
        df["gross_order_value"] = df["final_price_clean"] * df["quantity"]
    if {"gross_order_value","gst_amount"}.issubset(df.columns):
        df["revenue_incl_gst_observed"] = (
            df["gross_order_value"] + df["gst_amount"].fillna(0)
        )

    log.append({"step":"Cleaning complete","before":initial_rows,"after":len(df),
                "affected":initial_rows-len(df),
                "decision":"Standardised text/types; added anomaly flags and derived fields."})
    return df, pd.DataFrame(log)

def clean_csv(input_path, output_path, log_path=None):
    """Read CSV, clean it, write cleaned CSV and optional cleaning log."""
    data = pd.read_csv(input_path, low_memory=False)
    cleaned, log = clean_transactions(data)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(output_path, index=False)
    if log_path:
        Path(log_path).parent.mkdir(parents=True, exist_ok=True)
        log.to_csv(log_path, index=False)
    return cleaned, log
