# Student Performance & Engagement Analysis (EdTech)

Analyze student progress, clean survey responses, and visualize test scores to generate insights for personalized learning.

## Folder Structure
```
student-edtech-eda/
├── data/
│   ├── raw/                  # Original datasets (CSV/Excel)
│   └── processed/            # Cleaned datasets
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_visualizations.ipynb
├── src/
│   ├── data_cleaning.py
│   ├── eda.py
│   └── visualization.py
├── reports/
│   └── figures/              # Saved charts
├── requirements.txt
└── README.md
```

## Quickstart

1. Create and activate a virtual environment (any OS):
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. (Optional) Add your own dataset to `data/raw/` as CSV.
4. Open Jupyter and run the notebooks in order:
```bash
jupyter notebook notebooks/01_data_cleaning.ipynb
```
5. Outputs:
- Cleaned data at `data/processed/cleaned.csv`
- Charts saved in `reports/figures/`

---

## Dataset Columns (example)
- `Student_ID`, `Gender`, `Age`, `Attendance (%)`, `Study_Hours`
- `Math_Score`, `Science_Score`, `English_Score`
- `Survey_Response` in {Very Engaged, Engaged, Neutral, Disengaged}

## Notes
- Scores are clipped between 0–100.
- New columns are added: `Total_Score`, `Average_Score`, `Passed` (>= 40 average), `Engagement_Level` (ordinal 0–3).