import pandas as pd
from pathlib import Path
from scipy.stats import ttest_ind
from statsmodels.stats.proportion import proportions_ztest

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "processed"
RAW = BASE / "data" / "raw"

orders = pd.read_csv(DATA / "analysis_orders.csv")
orders["created_at"] = pd.to_datetime(orders["created_at"], utc=True).dt.tz_convert("Asia/Kolkata")
assignment = pd.read_csv(RAW / "experiment_assignment.csv")
assignment["assigned_at"] = pd.to_datetime(assignment["assigned_at"], utc=True)
orders = orders.merge(assignment, on="customer_id", how="inner")
orders["assigned_at"] = pd.to_datetime(orders["assigned_at"], utc=True)
orders = orders[(orders["created_at"].dt.tz_convert("UTC") >= orders["assigned_at"]) &
                (orders["since_launch"] == True) &
                (orders["status"] == "DELIVERED") &
                (orders["hour_band"] == "Night")].copy()

users = assignment[["customer_id", "experiment_group"]].drop_duplicates()
counts = orders.groupby("customer_id").size().rename("night_orders")
users = users.merge(counts, on="customer_id", how="left")
users["night_orders"] = users["night_orders"].fillna(0)
users["converted"] = (users["night_orders"] > 0).astype(int)

print("Group sizes")
print(users["experiment_group"].value_counts())

summary = users.groupby("experiment_group").agg(
    users=("customer_id", "count"),
    conversion=("converted", "mean"),
    orders_per_user=("night_orders", "mean")
)
print("\nUser metrics")
print(summary)

grouped = orders.groupby("experiment_group").agg(
    aov=("gmv", "mean"),
    orders=("order_id", "count")
)
print("\nAOV")
print(grouped)

# Variable contribution uses the night rider cost of ₹58 and packaging cost ₹7.
orders["variable_contribution"] = 0.22 * (orders["gmv"] - orders["discount"]) + orders["delivery_fee"] - 58 - 7
contrib = orders.groupby("customer_id")["variable_contribution"].sum().rename("contribution")
users = users.merge(contrib, on="customer_id", how="left")
users["contribution"] = users["contribution"].fillna(0)
print("\nContribution per assigned user")
print(users.groupby("experiment_group")["contribution"].mean())

control = users[users["experiment_group"] == "control"]
treatment = users[users["experiment_group"] == "free_delivery"]
print("\nConversion p-value:",
      proportions_ztest([treatment["converted"].sum(), control["converted"].sum()],
                        [len(treatment), len(control)])[1])
print("Frequency p-value:",
      ttest_ind(treatment["night_orders"], control["night_orders"], equal_var=False).pvalue)
