import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
orders = pd.read_csv(BASE_DIR / "data" / "raw" / "orders.csv")

print("Rows and columns:", orders.shape)
print("\nColumns:")
print(orders.columns.tolist())
print("\nMissing values:")
print(orders.isna().sum())
print("\nOrder status:")
print(orders["status"].value_counts(dropna=False))
print("\nCity values:")
print(orders["city"].value_counts(dropna=False))
print("\nSource system:")
print(orders["source_system"].value_counts(dropna=False))
print("\nTest orders:")
print(orders["is_test"].value_counts(dropna=False))
print("\nExact duplicate rows:", orders.duplicated().sum())
print("Duplicate order IDs:", orders["order_id"].duplicated().sum())
