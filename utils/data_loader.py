from pathlib import Path
import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_PATH = PROJECT_ROOT / "data" / "birth_rate_project_under_10000.csv"

REQUIRED_COLUMNS = {
    "location", "iso3", "year", "population", "births", "deaths",
    "fertility_rate", "life_expectancy", "median_age", "birth_rate_per_1000"
}

@st.cache_data(show_spinner="Loading demographic dataset...")
def load_data(file_bytes: bytes | None = None) -> pd.DataFrame:
    """Load and validate the CSV dataset. The source upload is CSV text despite its old .xls suffix."""
    if file_bytes is not None:
        from io import BytesIO
        df = pd.read_csv(BytesIO(file_bytes))
    else:
        if not DEFAULT_DATA_PATH.exists():
            raise FileNotFoundError(
                f"Dataset not found at {DEFAULT_DATA_PATH}. "
                "Place birth_rate_project_under_10000.csv in the data/ folder."
            )
        df = pd.read_csv(DEFAULT_DATA_PATH)

    df.columns = [str(c).strip().lower() for c in df.columns]
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError("Dataset is missing required columns: " + ", ".join(sorted(missing)))

    numeric = [
        "year", "population", "births", "deaths", "net_migration",
        "fertility_rate", "life_expectancy", "median_age", "birth_rate_per_1000"
    ]
    for col in numeric:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    for col in ["location", "iso3", "loc_type", "period"]:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()

    df = df.dropna(subset=["location", "year", "population", "births", "deaths"])
    df = df[df["population"] > 0].copy()
    df["year"] = df["year"].astype(int)
    df["death_rate_per_1000"] = (df["deaths"] / df["population"]) * 1000
    df["natural_change"] = df["births"] - df["deaths"]
    df["natural_growth_rate_per_1000"] = (
        df["birth_rate_per_1000"] - df["death_rate_per_1000"]
    )
    df["iso3"] = df["iso3"].fillna("")
    df = df.sort_values(["location", "year"]).reset_index(drop=True)
    return df
