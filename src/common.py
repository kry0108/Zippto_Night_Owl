from pathlib import Path
import json
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORTS_DIR = BASE_DIR / "reports"
LAUNCH_DATE = pd.Timestamp("2026-09-28 00:00:00", tz="Asia/Kolkata")

def load_costs():
    with open(RAW_DIR / "cost_sheet.json", "r", encoding="utf-8") as f:
        return json.load(f)

def load_analysis():
    path = PROCESSED_DIR / "analysis_orders.csv"
    if not path.exists():
        raise FileNotFoundError("Run src/05_prepare_analysis.py first.")
    df = pd.read_csv(path)
    df["created_at"] = pd.to_datetime(df["created_at"], utc=True).dt.tz_convert("Asia/Kolkata")
    df["order_date"] = df["created_at"].dt.date
    return df
