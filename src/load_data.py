import pandas as pd
from src.config import RAW_DATA_PATH

def load_raw_data():
    df = pd.read_csv(RAW_DATA_PATH)
    return df

def inspect_raw_data(df):
    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nCountry Names:")
    print(df["Country Name"].unique())

    print("\nYear Range:")
    print(df["Year"].min(), "to", df["Year"].max())

    print("\nNumber of Indicators:")
    print(df["Indicator Code"].nunique())

    print("\nFirst 5 rows:")
    print(df.head())