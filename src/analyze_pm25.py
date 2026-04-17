import matplotlib.pyplot as plt
from src.config import FIGURES_DIR, REPORTS_DIR

def create_pm25_trend_plot(model_df):
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(10, 5))
    plt.plot(model_df["Year"], model_df["pm25"], marker="o")
    plt.title("Sri Lanka PM2.5 Mean Annual Exposure")
    plt.xlabel("Year")
    plt.ylabel("PM2.5")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "pm25_trend.png")
    plt.close()

def create_pm25_change_plot(model_df):
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    temp_df = model_df.copy()
    temp_df["pm25_change"] = temp_df["pm25"].diff()

    plt.figure(figsize=(10, 5))
    plt.bar(temp_df["Year"], temp_df["pm25_change"])
    plt.title("Year-to-Year Change in PM2.5")
    plt.xlabel("Year")
    plt.ylabel("PM2.5 Change")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "pm25_change.png")
    plt.close()

def save_basic_report(model_df):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    summary = model_df["pm25"].describe()

    with open(REPORTS_DIR / "pm25_summary.txt", "w", encoding="utf-8") as f:
        f.write("PM2.5 Summary Statistics\n")
        f.write("========================\n\n")
        f.write(summary.to_string())