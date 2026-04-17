import pandas as pd
from src.config import (
    TARGET_CODE,
    FEATURE_CODES,
    COLUMN_RENAME_MAP,
    PROCESSED_DATA_PATH,
)

def build_model_dataset(df):
    selected_codes = [TARGET_CODE] + FEATURE_CODES

    wide_df = df.pivot(index="Year", columns="Indicator Code", values="Value").sort_index()

    model_df = wide_df[selected_codes].loc[1990:2020].copy()
    model_df = model_df.rename(columns=COLUMN_RENAME_MAP).reset_index()

    return model_df

def save_model_dataset(model_df):
    PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    model_df.to_csv(PROCESSED_DATA_PATH, index=False)
    print(f"Saved processed dataset to: {PROCESSED_DATA_PATH}")