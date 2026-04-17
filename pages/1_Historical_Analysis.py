import streamlit as st
import pandas as pd
from src.load_data import load_raw_data
from src.build_dataset import build_model_dataset

st.title("Historical Analysis")

df = load_raw_data()
model_df = build_model_dataset(df)

st.subheader("PM2.5 Over Time")
st.line_chart(model_df.set_index("Year")[["pm25"]])

temp_df = model_df.copy()
temp_df["pm25_change"] = temp_df["pm25"].diff()

st.subheader("Year-to-Year Change")
st.bar_chart(temp_df.set_index("Year")[["pm25_change"]])

st.subheader("Summary Statistics")
st.dataframe(model_df["pm25"].describe().to_frame(name="pm25"))

st.subheader("Highest PM2.5 Years")
st.dataframe(model_df.sort_values("pm25", ascending=False).head(5))

st.subheader("Lowest PM2.5 Years")
st.dataframe(model_df.sort_values("pm25", ascending=True).head(5))