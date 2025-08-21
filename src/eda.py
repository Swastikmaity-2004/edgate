import pandas as pd

SCORE_COLS = ["Math_Score", "Science_Score", "English_Score"]

def summary_statistics(df: pd.DataFrame) -> pd.DataFrame:
    return df.describe(include="all")

def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    num_cols = df.select_dtypes(include=["number"]).columns
    return df[num_cols].corr()

def performance_by_group(df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    cols = [c for c in ["Average_Score", "Attendance (%)", "Study_Hours"] if c in df.columns]
    return df.groupby(group_col)[cols].mean(numeric_only=True).sort_values("Average_Score", ascending=False)

def top_students(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    if "Average_Score" not in df.columns:
        return df.head(n)
    return df.sort_values("Average_Score", ascending=False).head(n)

def at_risk_students(df: pd.DataFrame, threshold: float = 40) -> pd.DataFrame:
    if "Average_Score" not in df.columns:
        return df.head(0)
    return df[df["Average_Score"] < threshold].sort_values("Average_Score")