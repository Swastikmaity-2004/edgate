import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

def _ensure_dir(path: str):
    Path(path).parent.mkdir(parents=True, exist_ok=True)

def plot_score_distributions(df: pd.DataFrame, out_dir: str = "reports/figures"):
    for col in [c for c in ["Math_Score", "Science_Score", "English_Score"] if c in df.columns]:
        plt.figure()
        df[col].hist()
        plt.title(f"Distribution of {col}")
        plt.xlabel(col)
        plt.ylabel("Count")
        _ensure_dir(f"{out_dir}/{col}_dist.png")
        plt.savefig(f"{out_dir}/{col}_dist.png", bbox_inches="tight")
        plt.close()

def plot_correlation_heatmap(df: pd.DataFrame, out_path: str = "reports/figures/correlation_heatmap.png"):
    corr = df.select_dtypes(include=["number"]).corr()
    plt.figure()
    plt.imshow(corr, interpolation="nearest")
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
    plt.yticks(range(len(corr.columns)), corr.columns)
    plt.title("Correlation Heatmap")
    plt.colorbar()
    _ensure_dir(out_path)
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()

def plot_boxplots_by_group(df: pd.DataFrame, group_col: str = "Gender", out_dir: str = "reports/figures"):
    cols = [c for c in ["Math_Score", "Science_Score", "English_Score"] if c in df.columns]
    for col in cols:
        plt.figure()
        df.boxplot(column=col, by=group_col)
        plt.title(f"{col} by {group_col}")
        plt.suptitle("")
        plt.xlabel(group_col)
        plt.ylabel(col)
        _ensure_dir(f"{out_dir}/{col}_by_{group_col}.png")
        plt.savefig(f"{out_dir}/{col}_by_{group_col}.png", bbox_inches="tight")
        plt.close()

def plot_attendance_vs_average(df: pd.DataFrame, out_path: str = "reports/figures/attendance_vs_average.png"):
    if "Attendance (%)" not in df.columns or "Average_Score" not in df.columns:
        return
    plt.figure()
    plt.scatter(df["Attendance (%)"], df["Average_Score"])
    plt.title("Attendance vs Average Score")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Average Score")
    _ensure_dir(out_path)
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()