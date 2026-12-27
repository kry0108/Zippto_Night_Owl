import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
orders = pd.read_csv(BASE_DIR / "data" / "raw" / "orders.csv")

# Compare order IDs that appear in both source systems.
source_count = orders.groupby("order_id")["source_system"].nunique()
both_ids = source_count[source_count == 2].index
one_source_ids = source_count[source_count == 1].index

print("Orders appearing in both systems:", len(both_ids))
print("Orders appearing in only one system:", len(one_source_ids))

compare_cols = [
    "customer_id", "store_id", "rider_id", "city", "status",
    "gmv", "discount", "delivery_fee", "promised_minutes",
    "delivered_minutes"
]
different = 0
for order_id in both_ids:
    rows = orders[orders["order_id"] == order_id]
    if any(rows[col].nunique(dropna=False) > 1 for col in compare_cols):
        different += 1

print("Order IDs with different business details:", different)
