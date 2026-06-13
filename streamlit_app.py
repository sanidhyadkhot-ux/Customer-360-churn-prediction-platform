import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Customer 360 Churn Dashboard", layout="wide")

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "gold" / "customer_360.csv")

st.title("Customer 360 + Churn Prediction Dashboard")
st.write("Learning portfolio app for exploring churn risk, CLV and retention opportunities.")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Customers", f"{df['customer_id'].nunique():,}")
col2.metric("High Risk Customers", f"{(df['churn_risk_band'] == 'High').sum():,}")
col3.metric("Average Churn Probability", f"{df['churn_probability'].mean():.2%}")
col4.metric("Total CLV Proxy", f"${df['clv_proxy'].sum():,.0f}")

risk = st.selectbox("Filter by churn risk", ["All", "Low", "Medium", "High"])
filtered = df if risk == "All" else df[df["churn_risk_band"] == risk]

st.subheader("Customer Risk Table")
st.dataframe(
    filtered[["customer_id", "initial_segment", "churn_probability", "churn_risk_band", "clv_proxy", "recommended_action"]]
    .sort_values("churn_probability", ascending=False)
    .head(100)
)
