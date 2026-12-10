"""
Task 1: Data Cleaning and Preprocessing
Dataset: Customer Personality Analysis (marketing_campaign.csv)

Run:
    pip install pandas
    python clean_data.py

The source CSV is expected at data/marketing_campaign.csv and is tab-separated.
"""
from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "marketing_campaign.csv"
OUTPUT_FILE = BASE_DIR / "output" / "marketing_campaign_cleaned.csv"
SUMMARY_FILE = BASE_DIR / "output" / "cleaning_summary.txt"

# 1. Load raw data (the Kaggle file is tab-separated).
df = pd.read_csv(INPUT_FILE, sep="\t")
rows_before, columns_before = df.shape
missing_before = df.isna().sum()
duplicates_before = int(df.duplicated().sum())

# 2. Standardize column names to lowercase snake_case.
df.columns = (
    df.columns.astype(str)
    .str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
    .str.strip("_")
)

# 3. Remove unnecessary leading/trailing whitespace from text columns.
for column in df.select_dtypes(include=["object"]).columns:
    df[column] = df[column].astype("string").str.strip()

# 4. Convert the customer enrollment date from DD-MM-YYYY text to datetime.
df["dt_customer"] = pd.to_datetime(
    df["dt_customer"], format="%d-%m-%Y", errors="coerce"
)

# 5. Impute missing income using the median.
income_median = df["income"].median()
missing_income_filled = int(df["income"].isna().sum())
df["income"] = df["income"].fillna(income_median)

# Income values in this dataset are whole numbers.
if np.all(np.isclose(df["income"], np.round(df["income"]))):
    df["income"] = df["income"].round().astype("int64")

# 6. Remove exact duplicate rows.
df = df.drop_duplicates().reset_index(drop=True)

# 7. Export dates in ISO YYYY-MM-DD format for unambiguous storage.
df["dt_customer"] = df["dt_customer"].dt.strftime("%Y-%m-%d")

# 8. Save cleaned dataset and a concise audit summary.
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False)

summary = f"""DATA CLEANING SUMMARY
=====================
Dataset: Customer Personality Analysis
Input shape: {rows_before} rows x {columns_before} columns
Output shape: {df.shape[0]} rows x {df.shape[1]} columns

Changes made:
1. Standardized column names to lowercase snake_case.
2. Trimmed leading/trailing whitespace from text columns.
3. Parsed dt_customer using the source format DD-MM-YYYY.
4. Filled {missing_income_filled} missing Income values with the median ({income_median:.1f}).
5. Removed {duplicates_before} exact duplicate rows.
6. Exported dt_customer in ISO YYYY-MM-DD format.

Validation:
- Missing values remaining: {int(df.isna().sum().sum())}
- Exact duplicate rows remaining: {int(df.duplicated().sum())}

Data quality notes:
- Rare marital-status labels (including Alone, Absurd and YOLO) were preserved,
  not silently recoded or deleted.
- Extreme income observations were not removed automatically; they should be
  investigated with domain context before any outlier treatment.
- No records were removed for outlier status.
"""
SUMMARY_FILE.write_text(summary, encoding="utf-8")
