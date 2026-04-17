from src.load_data import load_raw_data, inspect_raw_data
from src.build_dataset import build_model_dataset, save_model_dataset
from src.analyze_pm25 import create_pm25_trend_plot, create_pm25_change_plot, save_basic_report
from src.train_models import train_and_evaluate
from src.forecast_pm25 import forecast_future_pm25

def main():
    # Load
    df = load_raw_data()
    inspect_raw_data(df)

    # Build processed dataset
    model_df = build_model_dataset(df)
    print("\nProcessed dataset preview:")
    print(model_df.head())
    save_model_dataset(model_df)

    # Analysis
    create_pm25_trend_plot(model_df)
    create_pm25_change_plot(model_df)
    save_basic_report(model_df)

    # Train models
    train_and_evaluate(model_df)

    # Forecast
    forecast_future_pm25(model_df, forecast_years=5)

if __name__ == "__main__":
    main()