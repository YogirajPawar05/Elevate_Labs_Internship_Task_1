# Task 1: Data Cleaning and Preprocessing

## Project
**Dataset:** Customer Personality Analysis  
**Source:** [Kaggle – Customer Personality Analysis](https://www.kaggle.com/datasets/imakash3011/customer-personality-analysis)  
**Tool:** Python and Pandas

## Objective
Prepare the raw marketing campaign dataset for analysis by checking missing values, duplicate records, inconsistent text, date formats, column names, and data types.

## Repository structure
```text
task1-data-cleaning/
├── data/
│   └── marketing_campaign.csv
├── output/
│   ├── marketing_campaign_cleaned.csv
│   └── cleaning_summary.txt
├── clean_data.py
└── README.md
```

## Cleaning steps
1. Load the tab-separated source CSV.
2. Standardize column names to lowercase snake_case.
3. Trim leading and trailing whitespace in text columns.
4. Convert `dt_customer` from `DD-MM-YYYY` text to datetime.
5. Fill missing `income` values with the median.
6. Remove exact duplicate rows.
7. Export the date in ISO `YYYY-MM-DD` format.
8. Validate remaining missing values and duplicates.

## Run locally
Install the dependency:
```bash
pip install pandas
```

Place the original Kaggle file at `data/marketing_campaign.csv`, then run:
```bash
python clean_data.py
```

The script creates the cleaned CSV and cleaning summary inside `output/`.

## Important data-quality decisions
- Rare marital-status labels are preserved rather than automatically changed.
- Extreme income values are not deleted without domain validation.
- The cleaning script is reproducible and documents its transformations.

## Deliverables
- `output/marketing_campaign_cleaned.csv`
- `output/cleaning_summary.txt`
- `clean_data.py`
