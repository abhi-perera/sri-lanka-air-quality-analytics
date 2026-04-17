import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from src.config import REPORTS_DIR

def forecast_future_pm25(model_df, forecast_years=5):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    series = model_df.set_index("Year")["pm25"]

    model = ExponentialSmoothing(series, trend="add", seasonal=None)
    fitted_model = model.fit()

    forecast_values = fitted_model.forecast(forecast_years)

    last_year = series.index.max()
    future_year_index = list(range(last_year + 1, last_year + 1 + forecast_years))

    forecast_df = pd.DataFrame({
        "Year": future_year_index,
        "Forecast_PM25": forecast_values.values
    })

    forecast_df.to_csv(REPORTS_DIR / "future_pm25_forecast.csv", index=False)

    print(forecast_df)
    return forecast_df