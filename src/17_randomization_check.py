import pandas as pd
from pathlib import Path
from scipy.stats import chi2_contingency, ttest_ind

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data" / "raw"
customers = pd.read_csv(RAW / "customers.csv")
assignment = pd.read_csv(RAW / "experiment_assignment.csv")
data = assignment.merge(customers, on="customer_id", how="left")

print("Experiment Group Sizes")
print(assignment["experiment_group"].value_counts())

print("\nAssignment dates")
print(pd.to_datetime(assignment["assigned_at"], utc=True).dt.date.value_counts())

city_table = pd.crosstab(data["city"], data["experiment_group"])
print("\nCity distribution")
print(city_table)
print("City balance p-value:", chi2_contingency(city_table)[1])

data["signup_date"] = pd.to_datetime(data["signup_date"], errors="coerce", utc=True)
data["assigned_at"] = pd.to_datetime(data["assigned_at"], errors="coerce", utc=True)
data["signup_age_days"] = (data["assigned_at"] - data["signup_date"]).dt.days
a = data.loc[data["experiment_group"] == "control", "signup_age_days"].dropna()
b = data.loc[data["experiment_group"] == "free_delivery", "signup_age_days"].dropna()
print("Signup age mean control:", a.mean())
print("Signup age mean free delivery:", b.mean())
print("Signup age p-value:", ttest_ind(a, b, equal_var=False).pvalue)
