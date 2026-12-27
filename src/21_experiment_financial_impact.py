
import pandas as pd
from pathlib import Path
from scipy.stats import ttest_ind

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "processed"
RAW = BASE / "data" / "raw"

# Load orders and experiment assignment
orders = pd.read_csv(DATA / "analysis_orders.csv")
orders["created_at"] = pd.to_datetime(orders["created_at"], utc=True)

assignment = pd.read_csv(RAW / "experiment_assignment.csv")
assignment["assigned_at"] = pd.to_datetime(assignment["assigned_at"], utc=True)

# Join experiment group with orders
orders = orders.merge(assignment, on="customer_id", how="inner")

# Apply exactly the same filters as Script 18
orders = orders[
    (orders["created_at"] >= orders["assigned_at"]) &
    (orders["since_launch"] == True) &
    (orders["status"] == "DELIVERED") &
    (orders["hour_band"] == "Night")
].copy()

# Calculate variable contribution
orders["variable_contribution"] = (
    0.22 * (orders["gmv"] - orders["discount"])
    + orders["delivery_fee"] - 58 - 7
)

# Calculate contribution for each customer
user_contribution = (
    orders.groupby("customer_id")["variable_contribution"]
    .sum()
    .rename("contribution")
)

# Keep all assigned users, including users with zero orders
users = assignment[["customer_id", "experiment_group"]].drop_duplicates()
users = users.merge(user_contribution, on="customer_id", how="left")
users["contribution"] = users["contribution"].fillna(0)

# Separate experiment groups
control = users.loc[
    users["experiment_group"] == "control", "contribution"
]

free = users.loc[
    users["experiment_group"] == "free_delivery", "contribution"
]

# Calculate financial impact
difference = free.mean() - control.mean()
total_impact = difference * len(free)

print("FILTERED ORDER CHECK")
print("Total orders:", len(orders))
print("\nOrders by group:")
print(orders["experiment_group"].value_counts())

print("\nCONTRIBUTION CHECK")
print(
    orders.groupby("experiment_group")["variable_contribution"]
    .agg(["count", "sum", "mean"])
)

print("\nAVERAGE CONTRIBUTION PER ASSIGNED USER")
print("Control:", control.mean())
print("Free delivery:", free.mean())

print("\nINCREMENTAL CONTRIBUTION")
print("Difference per user:", difference)
print("Estimated total impact:", total_impact)

print(
    "Welch p-value:",
    ttest_ind(free, control, equal_var=False).pvalue
)
