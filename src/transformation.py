"""Transformation functions of the project: derived variables, aggregations, joins."""
import pandas as pd


def count_by(df, column):
    """Example: rows per value of column, with their share of the total, largest first."""
    counts = df[column].value_counts(dropna=False)
    return pd.DataFrame({"rows": counts, "share": (counts / counts.sum()).round(3)}).reset_index()
