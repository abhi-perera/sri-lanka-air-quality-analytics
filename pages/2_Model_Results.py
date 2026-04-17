import streamlit as st
import pandas as pd
from pathlib import Path

st.title("Model Results")

results_path = Path("outputs/models/model_results.csv")

if results_path.exists():
    results_df = pd.read_csv(results_path)
    st.subheader("Evaluation Metrics")
    st.dataframe(results_df)

    st.subheader("MAE Comparison")
    st.bar_chart(results_df.set_index("model")[["mae"]])

    st.subheader("RMSE Comparison")
    st.bar_chart(results_df.set_index("model")[["rmse"]])
else:
    st.warning("Model results file not found. Run main.py first.")