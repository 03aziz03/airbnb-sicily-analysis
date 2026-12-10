"""Cleaning functions of the project. Each one takes a table and returns a new one: no inplace=True on its input."""
import pandas as pd


def standardise_columns(df):
    """Example: column names in lower case, without surrounding spaces, words joined by underscores."""
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower().str.replace(r"\W+", "_", regex=True).str.strip("_")
    return df

def clean_price(series):
    return pd.to_numeric(
        series.astype(str)
              .str.replace(r"[$,]", "", regex=True),
        errors="coerce"
    )