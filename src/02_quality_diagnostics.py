import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW = BASE_DIR / "data" / "raw"
orders = pd.read_csv(RAW / "orders.csv")

print("Total rows:", len(orders))
print("Exact duplicate rows:", orders.duplicated().sum())
print("Duplicate order IDs:", orders["order_id"].duplicated().sum())
print("Test orders:", (orders["is_test"] == True).sum())
print("\nStatus counts:")
print(orders["status"].value_counts())
print("\nNegative GMV rows:", (orders["gmv"] < 0).sum())
print("\nMissing values:")
print(orders.isna().sum())

utc_rows = orders["created_at"].astype(str).str.endswith("Z").sum()
print("\nUTC timestamp rows:", utc_rows)
print("Non-UTC timestamp rows:", len(orders) - utc_rows)
print("\nUTC by source:")
orders["is_utc"] = orders["created_at"].astype(str).str.endswith("Z")
print(orders.groupby("source_system")["is_utc"].sum())
