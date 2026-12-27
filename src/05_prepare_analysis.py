import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
path = BASE_DIR / "data" / "processed" / "cleaned_orders.csv"
out_path = BASE_DIR / "data" / "processed" / "analysis_orders.csv"

orders = pd.read_csv(path)
orders["created_at"] = pd.to_datetime(orders["created_at"], utc=True).dt.tz_convert("Asia/Kolkata")
orders["order_date"] = orders["created_at"].dt.date
orders["order_hour"] = orders["created_at"].dt.hour
orders["hour_band"] = orders["order_hour"].apply(lambda h: "Night" if h in [0, 1, 2, 3] else "Day")
launch = pd.Timestamp("2026-09-28 00:00:00", tz="Asia/Kolkata")
orders["since_launch"] = orders["created_at"] >= launch

orders.to_csv(out_path, index=False)
print("Loaded rows:", len(orders))
print("Analysis dataset created:", out_path)
print(orders["hour_band"].value_counts())
print("Since launch:")
print(orders["since_launch"].value_counts())
