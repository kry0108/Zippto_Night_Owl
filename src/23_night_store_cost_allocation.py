
import pandas as pd
from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "processed"
RAW = BASE / "data" / "raw"

# Load analysis data
orders = pd.read_csv(DATA / "analysis_orders.csv")

orders["created_at"] = pd.to_datetime(
    orders["created_at"], utc=True
).dt.tz_convert("Asia/Kolkata")

# Find the last date using all orders since launch
last_date = orders.loc[
    orders["since_launch"] == True, "created_at"
].max().date()

# Keep delivered night orders since launch
orders = orders[
    (orders["since_launch"] == True) &
    (orders["status"] == "DELIVERED") &
    (orders["hour_band"] == "Night")
].copy()

orders["order_date"] = orders["created_at"].dt.date

# Load night-enabled stores
stores = pd.read_csv(RAW / "stores.csv")
enabled = stores[stores["night_enabled"] == True].copy()

# Create all store-night combinations
dates = pd.date_range(
    "2026-09-28",
    last_date,
    freq="D"
).date

store_nights = pd.MultiIndex.from_product(
    [enabled["store_id"].unique(), dates],
    names=["store_id", "order_date"]
).to_frame(index=False)

store_nights = store_nights.merge(
    enabled[["store_id", "city"]],
    on="store_id",
    how="left"
)

# Count night orders for each store and date
counts = (
    orders.groupby(["store_id", "order_date"])
    .size()
    .reset_index(name="night_orders")
)

store_nights = store_nights.merge(
    counts,
    on=["store_id", "order_date"],
    how="left"
)

store_nights["night_orders"] = (
    store_nights["night_orders"].fillna(0)
)

# Read fixed store cost
with open(RAW / "cost_sheet.json", "r", encoding="utf-8") as f:
    costs = json.load(f)

fixed = costs["night_store_cost_per_store_per_night_inr"]

store_nights["total_store_cost"] = fixed
store_nights["cost_per_order"] = 0.0

has_orders = store_nights["night_orders"] > 0

# Divide fixed cost among orders for each store-night
store_nights.loc[has_orders, "cost_per_order"] = (
    fixed / store_nights.loc[has_orders, "night_orders"]
)

# Save complete store-night data
store_nights.to_csv(
    DATA / "store_night_costs.csv",
    index=False
)

# Store-nights that received orders
allocated = store_nights[has_orders].copy()

allocated_orders = orders.groupby(
    ["store_id", "order_date"]
).size().reset_index(name="night_orders")

allocated_orders = allocated_orders.merge(
    allocated[
        ["store_id", "order_date", "city", "total_store_cost"]
    ],
    on=["store_id", "order_date"],
    how="left"
)

allocated_orders["allocated_store_cost"] = (
    allocated_orders["total_store_cost"]
)

allocated_orders.to_csv(
    DATA / "night_store_cost_allocation.csv",
    index=False
)

# Calculate hourly allocated store cost
hourly = orders.merge(
    store_nights[
        ["store_id", "order_date", "cost_per_order"]
    ],
    on=["store_id", "order_date"],
    how="left"
)

hourly_cost = (
    hourly.groupby("order_hour")["cost_per_order"]
    .sum()
    .reset_index()
)

hourly_cost = hourly_cost.rename(
    columns={"cost_per_order": "allocated_hour_cost"}
)

hourly_cost.to_csv(
    DATA / "hourly_store_cost.csv",
    index=False
)

# Print final cost summary
print("Total store-nights:", len(store_nights))
print(
    "Zero-order store-nights:",
    (store_nights["night_orders"] == 0).sum()
)
print("Total fixed store cost:", store_nights["total_store_cost"].sum())
print("Allocated store cost:", allocated["total_store_cost"].sum())
print(
    "Unallocated zero-order cost:",
    store_nights.loc[~has_orders, "total_store_cost"].sum()
)
