import pandas as pd

def aggregate_by_year(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate counts first, then calculate weighted rates."""
    grouped = df.groupby("year", as_index=False).agg(
        population=("population", "sum"),
        births=("births", "sum"),
        deaths=("deaths", "sum"),
        natural_change=("natural_change", "sum"),
    )
    grouped["birth_rate_per_1000"] = grouped["births"] / grouped["population"] * 1000
    grouped["death_rate_per_1000"] = grouped["deaths"] / grouped["population"] * 1000
    grouped["natural_growth_rate_per_1000"] = (
        grouped["birth_rate_per_1000"] - grouped["death_rate_per_1000"]
    )
    return grouped

def aggregate_snapshot(df: pd.DataFrame) -> dict:
    if df.empty:
        return {}
    population = df["population"].sum()
    births = df["births"].sum()
    deaths = df["deaths"].sum()
    birth_rate = births / population * 1000 if population else 0
    death_rate = deaths / population * 1000 if population else 0
    return {
        "population": population,
        "births": births,
        "deaths": deaths,
        "birth_rate": birth_rate,
        "death_rate": death_rate,
        "natural_growth": birth_rate - death_rate,
        "natural_change": births - deaths,
    }
