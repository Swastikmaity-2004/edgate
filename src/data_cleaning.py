import pandas as pd
import numpy as np
from pathlib import Path

ENGAGEMENT_MAP = {
    "very engaged": 3,
    "engaged": 2,
    "neutral": 1,
    "disengaged": 0
}

SCORE_COLS = ["Math_Score", "Science_Score", "English_Score"]
NUM_COLS = ["Age", "Attendance (%)", "Study_Hours"] + SCORE_COLS
CAT_COLS = ["Gender", "Survey_Response"]

def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)

def _standardize_strings(df: pd.DataFrame) -> pd.DataFrame:
    if "Survey_Response" in df.columns:
        df["Survey_Response"] = df["Survey_Response"].astype(str).str.strip().str.lower()
    if "Gender" in df.columns:
        df["Gender"] = df["Gender"].astype(str).str.strip().str.capitalize()
    return df

def _handle_missing(df: pd.DataFrame) -> pd.DataFrame:
    # Numeric: fill with median
    for c in [col for col in NUM_COLS if col in df.columns]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
        df[c] = df[c].fillna(df[c].median())
    # Categorical: fill with mode
    for c in [col for col in CAT_COLS if col in df.columns]:
        if df[c].isna().any():
            df[c] = df[c].fillna(df[c].mode().iloc[0])
    return df

def _clip_scores(df: pd.DataFrame) -> pd.DataFrame:
    for c in [col for col in SCORE_COLS if col in df.columns]:
        df[c] = df[c].clip(lower=0, upper=100)
    if "Attendance (%)" in df.columns:
        df["Attendance (%)"] = df["Attendance (%)"].clip(lower=0, upper=100)
    return df

def _add_features(df: pd.DataFrame) -> pd.DataFrame:
    # Total & average
    have = [c for c in SCORE_COLS if c in df.columns]
    if have:
        df["Total_Score"] = df[have].sum(axis=1)
        df["Average_Score"] = df[have].mean(axis=1)
        df["Passed"] = (df["Average_Score"] >= 40).astype(int)
    # Engagement ordinal
    if "Survey_Response" in df.columns:
        df["Engagement_Level"] = df["Survey_Response"].map(ENGAGEMENT_MAP).fillna(1).astype(int)
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = _standardize_strings(df)
    df = _handle_missing(df)
    df = _clip_scores(df)
    df = _add_features(df)
    return df

def save_cleaned(df: pd.DataFrame, out_path: str) -> None:
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)