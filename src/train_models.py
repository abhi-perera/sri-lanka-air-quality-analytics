import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

from src.config import MODELS_DIR
from src.utils import evaluate_predictions

def train_and_evaluate(model_df):
    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    train_df = model_df[model_df["Year"] <= 2015].copy()
    test_df = model_df[model_df["Year"] > 2015].copy()

    X_train = train_df.drop(columns=["pm25"])
    y_train = train_df["pm25"]

    X_test = test_df.drop(columns=["pm25"])
    y_test = test_df["pm25"]

    results = []

    # Linear Regression
    lr = LinearRegression()
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)
    results.append(evaluate_predictions(y_test, lr_pred, "Linear Regression"))
    joblib.dump(lr, MODELS_DIR / "linear_regression.pkl")

    # Random Forest
    rf = RandomForestRegressor(n_estimators=200, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    results.append(evaluate_predictions(y_test, rf_pred, "Random Forest"))
    joblib.dump(rf, MODELS_DIR / "random_forest.pkl")

    results_df = pd.DataFrame(results)
    results_df.to_csv(MODELS_DIR / "model_results.csv", index=False)

    print(results_df)
    return results_df