import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "processed"

hourly = pd.read_csv(DATA / "hourly_unit_economics.csv")
store_cost = pd.read_csv(DATA / "hourly_store_cost.csv")
hourly = hourly.merge(store_cost, on="order_hour", how="left")
hourly["allocated_store_cost"] = hourly["allocated_hour_cost"].fillna(0)
hourly["final_contribution"] = hourly["total_contribution"] - hourly["allocated_store_cost"]
hourly["final_contribution_per_order"] = hourly["final_contribution"] / hourly["orders"]
hourly.to_csv(DATA / "final_hourly_economics.csv", index=False)

print(hourly.to_string(index=False))
print("\nVariable contribution:", hourly["total_contribution"].sum())
print("Allocated store costs:", hourly["allocated_store_cost"].sum())
print("Note: subtract zero-order store costs separately for full total.")
