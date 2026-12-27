import streamlit as st
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "processed"
RAW = BASE / "data" / "raw"

st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)

@st.cache_data
def load_data():
    orders = pd.read_csv(DATA / "analysis_orders.csv")
    orders["city"] = orders["city"].str.strip().str.title()
    orders["created_at"] = pd.to_datetime(
        orders["created_at"], utc=True
    ).dt.tz_convert("Asia/Kolkata")

    orders["order_date"] = orders["created_at"].dt.date
    orders["week_start"] = (
        orders["created_at"].dt.to_period("W-SUN")
        .dt.start_time.dt.date
    )
    orders["order_hour"] = orders["created_at"].dt.hour

    assignments = pd.read_csv(RAW / "experiment_assignment.csv")
    orders = orders.merge(
        assignments[["customer_id", "experiment_group", "assigned_at"]],
        on="customer_id",
        how="left"
    )
    orders["experiment_group"] = (
        orders["experiment_group"].fillna("Not assigned")
    )

    return orders

orders = load_data()

st.title("🌙 Zippto Night Owl")
st.caption("Quick-commerce performance | Night operations and unit economics")

# Use orders since launch
orders = orders[orders["since_launch"] == True].copy()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

cities = sorted(orders["city"].dropna().unique().tolist())
selected_cities = st.sidebar.multiselect(
    "City",
    cities,
    default=cities
)

min_date = orders["order_date"].min()
max_date = orders["order_date"].max()

date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

hour_range = st.sidebar.slider(
    "Order hour",
    min_value=0,
    max_value=23,
    value=(0, 23)
)

weeks = sorted(orders["week_start"].dropna().unique())
week_labels = [str(w) for w in weeks]

selected_weeks = st.sidebar.multiselect(
    "Week starting",
    week_labels,
    default=week_labels
)

groups = sorted(orders["experiment_group"].unique().tolist())
selected_groups = st.sidebar.multiselect(
    "Experiment group",
    groups,
    default=groups
)

# Apply filters
if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered = orders[
    (orders["city"].isin(selected_cities)) &
    (orders["order_date"] >= start_date) &
    (orders["order_date"] <= end_date) &
    (orders["order_hour"].between(hour_range[0], hour_range[1])) &
    (orders["week_start"].astype(str).isin(selected_weeks))
].copy()

# Keep group comparison independent of the group filter
comparison_data = filtered.copy()

filtered = filtered[
    filtered["experiment_group"].isin(selected_groups)
].copy()

delivered = filtered[filtered["status"] == "DELIVERED"].copy()
refunded = filtered[filtered["status"] == "REFUNDED"].copy()

# KPI calculations
total_orders = len(delivered)
total_gmv = delivered["gmv"].sum()
aov = total_gmv / total_orders if total_orders else 0

gross_gmv = delivered["gmv"].clip(lower=0).sum()
refund_gmv = refunded["gmv"].abs().sum()
refund_rate = (
    refund_gmv / (gross_gmv + refund_gmv) * 100
    if gross_gmv + refund_gmv > 0 else 0
)

on_time = (
    (delivered["delivered_minutes"] <= delivered["promised_minutes"]).mean() * 100
    if total_orders else 0
)

night_orders = delivered[delivered["hour_band"] == "Night"]
night_share = (
    len(night_orders) / total_orders * 100
    if total_orders else 0
)

st.subheader("Business Overview")

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Delivered Orders", f"{total_orders:,}")
c2.metric("Delivered GMV", f"₹{total_gmv:,.0f}")
c3.metric("Average Order Value", f"₹{aov:,.2f}")
c4.metric("Refund Rate", f"{refund_rate:.2f}%")
c5.metric("On-time Delivery", f"{on_time:.2f}%")

c6, c7 = st.columns(2)
c6.metric("Night Orders", f"{len(night_orders):,}")
c7.metric("Night Share", f"{night_share:.2f}%")

st.divider()

# City performance
st.subheader("City Performance")

if not delivered.empty:
    city_data = delivered.groupby("city").agg(
        orders=("order_id", "count"),
        gmv=("gmv", "sum")
    ).reset_index()

    left, right = st.columns(2)
    with left:
        st.write("Delivered Orders by City")
        st.bar_chart(city_data.set_index("city")["orders"])

    with right:
        st.write("GMV by City")
        st.bar_chart(city_data.set_index("city")["gmv"])
else:
    st.info("No delivered orders for the selected filters.")

st.divider()

# Hourly and weekly trends
st.subheader("Order Trends")

left, right = st.columns(2)

with left:
    st.write("Delivered Orders by Hour")
    if not delivered.empty:
        hourly = delivered.groupby("order_hour").size()
        st.line_chart(hourly)

with right:
    st.write("Delivered Orders by Week")
    if not delivered.empty:
        weekly = delivered.groupby("week_start").size()
        st.line_chart(weekly)

st.divider()

# Night and day comparison
st.subheader("Day vs Night Performance")

if not delivered.empty:
    band_data = delivered.groupby("hour_band").agg(
        orders=("order_id", "count"),
        average_gmv=("gmv", "mean"),
        average_delivery_time=("delivered_minutes", "mean")
    ).reset_index()

    st.dataframe(band_data, use_container_width=True)

st.divider()

# Experiment comparison
st.subheader("Free Delivery Experiment")

experiment_orders = comparison_data[
    (comparison_data["status"] == "DELIVERED") &
    (comparison_data["hour_band"] == "Night")
].copy()

if not experiment_orders.empty:
    assigned_users = pd.read_csv(
        RAW / "experiment_assignment.csv"
    )

    group_users = assigned_users.groupby(
        "experiment_group"
    )["customer_id"].nunique()

    group_orders = experiment_orders.groupby(
        "experiment_group"
    )["order_id"].count()

    experiment_table = pd.DataFrame({
        "assigned_users": group_users,
        "night_orders": group_orders
    }).fillna(0)

    experiment_table["night_orders_per_user"] = (
        experiment_table["night_orders"] /
        experiment_table["assigned_users"]
    )

    st.dataframe(experiment_table, use_container_width=True)
    st.bar_chart(experiment_table["night_orders_per_user"])
else:
    st.info("No night experiment orders for the selected filters.")

st.caption(
    "Experiment frequency uses all assigned users as the denominator. "
    "Main dashboard metrics use the selected filters."
)

st.divider()

# Order-level drilldown
st.subheader("Order-Level Details")

detail_columns = [
    "order_id",
    "customer_id",
    "city",
    "created_at",
    "order_hour",
    "hour_band",
    "status",
    "gmv",
    "discount",
    "delivery_fee",
    "delivered_minutes",
    "promised_minutes",
    "experiment_group"
]

available_columns = [
    col for col in detail_columns if col in filtered.columns
]

st.write(f"Showing {len(filtered):,} matching orders")
st.dataframe(
    filtered[available_columns].sort_values(
        "created_at", ascending=False
    ),
    use_container_width=True,
    height=400
)

csv = filtered[available_columns].to_csv(index=False).encode("utf-8")

st.download_button(
    "Download filtered orders",
    data=csv,
    file_name="zippto_filtered_orders.csv",
    mime="text/csv"
)
