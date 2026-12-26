import pandas as pd
from pathlib import Path


# ============================================================
# DATASET PATH
# ============================================================

DATA_DIR = Path("data")


# ============================================================
# LOAD DATASETS
# ============================================================

datasets = {
    "Customers": DATA_DIR / "customers.csv",
    "Sales": DATA_DIR / "sales.csv",
    "Customer Churn": DATA_DIR / "customer_churn.csv"
}


# ============================================================
# TEST EACH DATASET
# ============================================================

for name, path in datasets.items():

    print("\n" + "=" * 60)
    print(f"TESTING: {name}")
    print("=" * 60)

    # Check file exists
    if not path.exists():

        print(f"❌ File not found: {path}")
        continue

    try:

        df = pd.read_csv(path)

        print("✅ Dataset loaded successfully")

        print(f"File       : {path}")
        print(f"Rows       : {df.shape[0]}")
        print(f"Columns    : {df.shape[1]}")

        print("\nColumns:")
        print(list(df.columns))

        print("\nFirst 5 rows:")
        print(df.head())

        print("\nMissing values:")
        print(df.isnull().sum())

        print("\nData types:")
        print(df.dtypes)

        print("\nDuplicate rows:")
        print(df.duplicated().sum())

    except Exception as e:

        print(f"❌ Error loading dataset")
        print(e)