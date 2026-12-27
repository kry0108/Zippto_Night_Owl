import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"

orders = pd.read_csv(RAW_DIR / "orders.csv")
print("Original rows:", len(orders))

orders = orders.drop_duplicates()
print("After exact duplicates:", len(orders))

orders = orders[orders["is_test"] == False].copy()
print("After test orders:", len(orders))

orders["source_priority"] = orders["source_system"].map({"app": 0, "legacy_pos": 1})
orders = orders.sort_values("source_priority")
orders = orders.drop_duplicates(subset="order_id")

print("Final rows:", len(orders))
print("Total rows removed:", 340249 - len(orders))
print("Remaining duplicate IDs:", orders["order_id"].duplicated().sum())
