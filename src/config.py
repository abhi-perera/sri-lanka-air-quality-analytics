from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "environment_lka.csv"
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed" / "model_dataset.csv"

FIGURES_DIR = BASE_DIR / "outputs" / "figures"
REPORTS_DIR = BASE_DIR / "outputs" / "reports"
MODELS_DIR = BASE_DIR / "outputs" / "models"

TARGET_CODE = "EN.ATM.PM25.MC.M3"

FEATURE_CODES = [
    "AG.LND.PRCP.MM",
    "AG.LND.FRST.ZS",
    "EN.GHG.ALL.PC.CE.AR5",
    "EN.GHG.CO2.TR.MT.CE.AR5",
    "EG.ELC.RNEW.ZS",
    "EG.FEC.RNEW.ZS",
]

COLUMN_RENAME_MAP = {
    "EN.ATM.PM25.MC.M3": "pm25",
    "AG.LND.PRCP.MM": "precipitation",
    "AG.LND.FRST.ZS": "forest_area_pct",
    "EN.GHG.ALL.PC.CE.AR5": "ghg_per_capita",
    "EN.GHG.CO2.TR.MT.CE.AR5": "transport_co2",
    "EG.ELC.RNEW.ZS": "renewable_electricity_pct",
    "EG.FEC.RNEW.ZS": "renewable_energy_pct",
}