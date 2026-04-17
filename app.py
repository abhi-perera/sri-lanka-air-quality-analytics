import streamlit as st
import pandas as pd
from src.load_data import load_raw_data
from src.build_dataset import build_model_dataset

st.set_page_config(
    page_title="Sri Lanka Air Quality Dashboard",
    page_icon="🌫️",
    layout="wide"
)

st.title("Sri Lanka Air Quality Dashboard")
st.caption("Historical analysis and annual PM2.5 forecasting for Sri Lanka")

df = load_raw_data()
model_df = build_model_dataset(df)

latest_year = int(model_df["Year"].max())
latest_pm25 = float(model_df["pm25"].iloc[-1])
avg_pm25 = float(model_df["pm25"].mean())

col1, col2, col3 = st.columns(3)
col1.metric("Latest Year", latest_year)
col2.metric("Latest PM2.5", f"{latest_pm25:.2f}")
col3.metric("Average PM2.5", f"{avg_pm25:.2f}")

st.subheader("PM2.5 Trend")
chart_df = model_df.set_index("Year")[["pm25"]]
st.line_chart(chart_df)

st.info("Use the left sidebar to open Historical Analysis, Model Results, Forecast, and About pages.")