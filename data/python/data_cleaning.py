
"""
Project: Retail Sales Analysis
Purpose: Clean and explore retail sales data.

Du an: Phan tich doanh thu ban le.
Muc dich: Lam sach va kham pha du lieu.
"""

from pathlib import Path

import pandas as pd

# Define project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

INPUT_FILE = DATA_DIR / "retail_sales.csv"
OUTPUT_FILE = DATA_DIR / "cleaned_retail_sales.csv"


def main():
    """Load and inspect the retail sales dataset."""

    if not INPUT_FILE.exists():
        print(f"Dataset not found: {INPUT_FILE}")
        print("Please add retail_sales.csv to the data folder.")
        return

    df = pd.read_csv(INPUT_FILE)

    print("Dataset shape:", df.shape)
    print("\nFirst five rows:")
    print(df.head())

    print("\nColumn information:")
    df.info()

    print("\nMissing values:")
    print(df.isnull().sum())

    # TODO: Clean missing values and duplicates.
    # TODO: Validate data types and business rules.
    # TODO: Save the cleaned dataset.


if __name__ == "__main__":
    main()
