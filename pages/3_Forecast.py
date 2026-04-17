import streamlit as st
import pandas as pd
from pathlib import Path

st.title("Forecast")

forecast_path = Path("outputs/reports/future_pm25_forecast.csv")

if forecast_path.exists():
    forecast_df = pd.read_csv(forecast_path)

    st.subheader("Future PM2.5 Forecast")
    st.dataframe(forecast_df)

    st.line_chart(forecast_df.set_index("Year")[["Forecast_PM25"]])
else:
    st.warning("Forecast file not found. Run main.py first.")