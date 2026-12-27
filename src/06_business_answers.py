
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "processed"

df = pd.read_csv(DATA / "analysis_orders.csv")

df["created_at"] = pd.to_datetime(
    df["created_at"], utc=True
).dt.tz_convert("Asia/Kolkata")

# Standardize city names
city_map = {
    "bengaluru": "Bengaluru",
    "bangalore": "Bengaluru",
    "blr": "Bengaluru",
    "mumbai": "Mumbai",
    "bombay": "Mumbai",
    "gurugram": "Gurugram",
    "gurgaon": "Gurugram",
    "hyderabad": "Hyderabad",
    "hyd": "Hyderabad"
}

df["city"] = (
    df["city"].astype(str).str.strip().str.lower().map(city_map)
)

since = df[df["since_launch"] == True].copy()

delivered = since[since["status"] == "DELIVERED"].copy()

gmv_rows = since[
    since["status"].isin(["DELIVERED", "REFUNDED"])
].copy()

print("Q1 delivered all weeks:", (df["status"] == "DELIVERED").sum())

# Q2 Net GMV by city
print("\nQ2 net GMV by city:")
print(
    gmv_rows.groupby("city")["gmv"]
    .sum()
    .sort_values(ascending=False)
)

print("Gross GMV:", gmv_rows.loc[gmv_rows["gmv"] > 0, "gmv"].sum())
print("Refunded GMV:", -gmv_rows.loc[gmv_rows["gmv"] < 0, "gmv"].sum())
print("Net GMV:", gmv_rows["gmv"].sum())

# Q3 Night order share
night = delivered[delivered["hour_band"] == "Night"]
day = delivered[delivered["hour_band"] == "Day"]

print("\nQ3 night share:")
print(
    "Night:", len(night),
    "Day:", len(day),
    "Share:", len(night) / len(delivered) * 100
)

# Q4 Average order value
print("\nQ4 AOV:")
print("Night:", night["gmv"].mean())
print("Day:", day["gmv"].mean())

# Q5 On-time delivery rate
print("\nQ5 on-time rate:")
print(
    "Night:",
    (night["delivered_minutes"] <= night["promised_minutes"]).mean() * 100
)
print(
    "Day:",
    (day["delivered_minutes"] <= day["promised_minutes"]).mean() * 100
)

# Q8 Repeat night customers
print("\nQ8 repeat night customer rate:")
counts = night.groupby("customer_id").size()

print(
    "Customers:", len(counts),
    "Repeat:", (counts >= 2).sum(),
    "Rate:", (counts >= 2).mean() * 100
)

# Q9 Refund rate
# Denominator includes delivered GMV and refunded GMV (absolute values)
print("\nQ9 refund rate:")

for band in ["Day", "Night"]:
    part = gmv_rows[gmv_rows["hour_band"] == band]

    gross = part.loc[part["gmv"] > 0, "gmv"].sum()
    refund = -part.loc[part["gmv"] < 0, "gmv"].sum()

    total_gmv = gross + refund

    rate = refund / total_gmv * 100 if total_gmv else 0

    print(band, rate)
