import pandas as pd
from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "processed"
RAW = BASE / "data" / "raw"

orders = pd.read_csv(DATA / "analysis_orders.csv")
orders["created_at"] = pd.to_datetime(orders["created_at"], utc=True).dt.tz_convert("Asia/Kolkata")
orders = orders[(orders["since_launch"] == True) & (orders["status"] == "DELIVERED")].copy()
orders["order_hour"] = orders["created_at"].dt.hour

rider = pd.read_csv(RAW / "cost_rider_by_hour.csv")
with open(RAW / "cost_sheet.json", "r", encoding="utf-8") as f:
    costs = json.load(f)

orders = orders.merge(rider, left_on="order_hour", right_on="hour", how="left")
orders["net_revenue"] = costs["gross_margin_on_goods"] * (orders["gmv"] - orders["discount"]) + orders["delivery_fee"]
orders["contribution"] = orders["net_revenue"] - orders["rider_cost_per_order"] - costs["packaging_cost_per_order"]

hourly = orders.groupby("order_hour").agg(
    orders=("order_id", "count"),
    total_contribution=("contribution", "sum")
).reset_index()
hourly["contribution_per_order"] = hourly["total_contribution"] / hourly["orders"]
hourly.to_csv(DATA / "hourly_unit_economics.csv", index=False)
print(hourly.to_string(index=False))
