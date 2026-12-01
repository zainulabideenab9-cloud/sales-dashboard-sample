import pandas as pd, streamlit as st
st.title("Sales & Operations Dashboard")
df = pd.read_csv("demo_sales_CLEAN.csv", parse_dates=["order_date"])
df = df[~df["returned"]]
region = st.sidebar.selectbox("Region", ["All"] + sorted(df.region.unique()))
if region != "All": df = df[df.region == region]
c1, c2, c3 = st.columns(3)
c1.metric("Revenue", f"${df.revenue.sum():,.0f}"); c2.metric("Orders", f"{len(df):,}"); c3.metric("AOV", f"${df.revenue.mean():,.2f}")
st.line_chart(df.groupby(df.order_date.dt.to_period("M").astype(str)).revenue.sum())
st.bar_chart(df.groupby("product").revenue.sum().sort_values(ascending=False).head(8))
