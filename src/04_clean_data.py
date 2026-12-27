import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
OUT_DIR = BASE_DIR / "data" / "processed"
OUT_DIR.mkdir(exist_ok=True)

orders = pd.read_csv(RAW_DIR / "orders.csv")
original_rows = len(orders)

# Remove exact duplicate records first.
orders = orders.drop_duplicates()

# Remove test orders.
orders = orders[orders["is_test"] == False].copy()

# Convert both timestamp sources to IST.
app = orders[orders["source_system"] == "app"].copy()
legacy = orders[orders["source_system"] == "legacy_pos"].copy()

app["created_at"] = pd.to_datetime(app["created_at"]).dt.tz_localize("Asia/Kolkata")
legacy["created_at"] = pd.to_datetime(legacy["created_at"], utc=True).dt.tz_convert("Asia/Kolkata")

orders = pd.concat([app, legacy], ignore_index=True)
orders["source_priority"] = orders["source_system"].map({"app": 0, "legacy_pos": 1})
orders = orders.sort_values("source_priority")
orders = orders.drop_duplicates(subset="order_id", keep="first")
orders = orders.drop(columns=["source_priority"])

city_map = {
    "Bengaluru": "Bengaluru", "Bangalore": "Bengaluru", "BLR": "Bengaluru",
    "Mumbai": "Mumbai", "mumbai": "Mumbai", "Bombay": "Mumbai",
    "Gurugram": "Gurugram", "gurugram": "Gurugram", "Gurgaon": "Gurugram",
    "Hyderabad": "Hyderabad", "hyderabad": "Hyderabad", "Hyd": "Hyderabad"
}
orders["city"] = orders["city"].replace(city_map)

out_path = OUT_DIR / "cleaned_orders.csv"
orders.to_csv(out_path, index=False)

print("Original rows:", original_rows)
print("Cleaned rows:", len(orders))
print("Total rows removed:", original_rows - len(orders))
print("Saved:", out_path)
print("\nCity counts:")
print(orders["city"].value_counts())
print("\nFinal checks")
print("Duplicate order IDs:", orders["order_id"].duplicated().sum())
print("Test orders:", (orders["is_test"] == True).sum())
print("Missing cities:", orders["city"].isna().sum())
print("Status:")
print(orders["status"].value_counts())
