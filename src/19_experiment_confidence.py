
import pandas as pd
from pathlib import Path
from scipy.stats import t

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "processed"
RAW = BASE / "data" / "raw"

orders = pd.read_csv(DATA / "analysis_orders.csv")
orders["created_at"] = pd.to_datetime(orders["created_at"], utc=True)

assignment = pd.read_csv(RAW / "experiment_assignment.csv")
assignment["assigned_at"] = pd.to_datetime(assignment["assigned_at"], utc=True)

orders = orders.merge(assignment, on="customer_id", how="inner")

# Keep only orders placed after experiment assignment
orders = orders[
    (orders["created_at"] >= orders["assigned_at"]) &
    (orders["since_launch"] == True) &
    (orders["status"] == "DELIVERED") &
    (orders["hour_band"] == "Night")
].copy()

users = assignment[["customer_id", "experiment_group"]].drop_duplicates()

counts = orders.groupby("customer_id").size().rename("night_orders")
users = users.merge(counts, on="customer_id", how="left")
users["night_orders"] = users["night_orders"].fillna(0)

# Calculate contribution after variable costs
orders["variable_contribution"] = (
    0.22 * (orders["gmv"] - orders["discount"])
    + orders["delivery_fee"] - 58 - 7
)

contrib = orders.groupby("customer_id")["variable_contribution"].sum().rename("contribution")
users = users.merge(contrib, on="customer_id", how="left")
users["contribution"] = users["contribution"].fillna(0)


def welch_ci(a, b):
    diff = b.mean() - a.mean()

    se = (
        a.var(ddof=1) / len(a) +
        b.var(ddof=1) / len(b)
    ) ** 0.5

    df = (
        (a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)) ** 2 /
        (
            (a.var(ddof=1) / len(a)) ** 2 / (len(a) - 1) +
            (b.var(ddof=1) / len(b)) ** 2 / (len(b) - 1)
        )
    )

    margin = t.ppf(0.975, df) * se

    return diff, diff - margin, diff + margin


print("95% CONFIDENCE INTERVALS")

for metric in ["night_orders", "contribution"]:
    control = users.loc[users["experiment_group"] == "control", metric]
    treatment = users.loc[users["experiment_group"] == "free_delivery", metric]

    diff, lower, upper = welch_ci(control, treatment)

    print("\n", metric)
    print("Difference:", round(diff, 4))
    print("Lower limit:", round(lower, 4))
    print("Upper limit:", round(upper, 4))
