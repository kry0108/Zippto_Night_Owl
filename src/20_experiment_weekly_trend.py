import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
orders = pd.read_csv(BASE / "data" / "processed" / "analysis_orders.csv")
orders["created_at"] = pd.to_datetime(orders["created_at"], utc=True).dt.tz_convert("Asia/Kolkata")
assignment = pd.read_csv(BASE / "data" / "raw" / "experiment_assignment.csv")
orders = orders.merge(assignment[["customer_id", "experiment_group"]], on="customer_id", how="inner")
orders = orders[(orders["since_launch"] == True) & (orders["status"] == "DELIVERED") &
                (orders["hour_band"] == "Night")].copy()
orders["week"] = orders["created_at"].dt.to_period("W").astype(str)

weekly = orders.groupby(["week", "experiment_group"]).size().unstack(fill_value=0)
sizes = assignment["experiment_group"].value_counts()
weekly["control_per_user"] = weekly["control"] / sizes["control"]
weekly["free_delivery_per_user"] = weekly["free_delivery"] / sizes["free_delivery"]
weekly["lift_pct"] = (weekly["free_delivery_per_user"] / weekly["control_per_user"] - 1) * 100
print(weekly)
