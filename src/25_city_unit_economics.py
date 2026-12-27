
import pandas as pd
from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "processed"
RAW = BASE / "data" / "raw"

orders = pd.read_csv(DATA / "analysis_orders.csv")

orders["created_at"] = pd.to_datetime(
    orders["created_at"], utc=True
).dt.tz_convert("Asia/Kolkata")

orders["order_date"] = orders["created_at"].dt.date
orders["order_hour"] = orders["created_at"].dt.hour

# Standardize city names
city_map = {
    "bengaluru": "Bengaluru",
    "bangalore": "Bengaluru",
    "blr": "Bengaluru",
    "gurugram": "Gurugram",
    "gurgaon": "Gurugram",
    "hyderabad": "Hyderabad",
    "hyd": "Hyderabad",
    "mumbai": "Mumbai",
    "bombay": "Mumbai"
}

orders["city"] = orders["city"].str.strip().str.lower().map(city_map)

orders = orders[
    (orders["since_launch"] == True) &
    (orders["status"] == "DELIVERED")
].copy()

rider = pd.read_csv(RAW / "cost_rider_by_hour.csv")

with open(RAW / "cost_sheet.json", "r", encoding="utf-8") as f:
    costs = json.load(f)

orders = orders.merge(
    rider,
    left_on="order_hour",
    right_on="hour",
    how="left"
)

orders["net_revenue"] = (
    costs["gross_margin_on_goods"] *
    (orders["gmv"] - orders["discount"]) +
    orders["delivery_fee"]
)

orders["contribution_before_store_cost"] = (
    orders["net_revenue"] -
    orders["rider_cost_per_order"] -
    costs["packaging_cost_per_order"]
)

# Calculate city and hour-band contribution
city_band = orders.groupby(["city", "hour_band"]).agg(
    total_orders=("order_id", "count"),
    total_gmv=("gmv", "sum"),
    contribution_before_store_cost=(
        "contribution_before_store_cost", "sum"
    )
).reset_index()

# Load store-night costs
store_nights = pd.read_csv(DATA / "store_night_costs.csv")
store_nights["order_date"] = pd.to_datetime(
    store_nights["order_date"]
).dt.date

store_nights["city"] = (
    store_nights["city"].str.strip().str.lower().map(city_map)
)

# Count night orders by store and date
night_orders = orders[orders["hour_band"] == "Night"]

order_counts = night_orders.groupby(
    ["store_id", "order_date"]
).size().reset_index(name="actual_orders")

# Merge order counts using a separate column name
store_nights = store_nights.merge(
    order_counts,
    on=["store_id", "order_date"],
    how="left"
)

store_nights["actual_orders"] = store_nights["actual_orders"].fillna(0)

# Separate allocated and zero-order costs
has_orders = store_nights["actual_orders"] > 0

store_nights["allocated_store_cost"] = 0.0
store_nights["zero_order_store_cost"] = 0.0

store_nights.loc[
    has_orders, "allocated_store_cost"
] = store_nights.loc[has_orders, "total_store_cost"]

store_nights.loc[
    ~has_orders, "zero_order_store_cost"
] = store_nights.loc[~has_orders, "total_store_cost"]

# Calculate city-level costs
allocated_city = store_nights.groupby("city").agg(
    allocated_store_cost=("allocated_store_cost", "sum"),
    zero_order_store_cost=("zero_order_store_cost", "sum")
).reset_index()

# Merge costs with city results
city_band = city_band.merge(
    allocated_city,
    on="city",
    how="left"
)

city_band[
    ["allocated_store_cost", "zero_order_store_cost"]
] = city_band[
    ["allocated_store_cost", "zero_order_store_cost"]
].fillna(0)
 # Night store costs should not be deducted from Day
day_rows = city_band["hour_band"] == "Day"

city_band.loc[day_rows, "allocated_store_cost"] = 0
city_band.loc[day_rows, "zero_order_store_cost"] = 0

# Apply fixed store costs only to Night
day_rows = city_band["hour_band"] == "Day"

city_band.loc[day_rows, "allocated_store_cost"] = 0
city_band.loc[day_rows, "zero_order_store_cost"] = 0

city_band["final_contribution"] = (
    city_band["contribution_before_store_cost"] -
    city_band["allocated_store_cost"] -
    city_band["zero_order_store_cost"]
)

city_band["contribution_per_order"] = (
    city_band["final_contribution"] /
    city_band["total_orders"]
)

city_band.to_csv(DATA / "city_unit_economics.csv", index=False)

print(city_band.to_string(index=False))
print("\nSaved city_unit_economics.csv")
