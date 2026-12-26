from pathlib import Path
import pandas as pd
# ============================================================
# DATA DIRECTORY
# ============================================================
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
print("Data folder:")
print(DATA_DIR)
# ============================================================
# SHOW AVAILABLE CSV FILES
# ============================================================
csv_files = list(DATA_DIR.glob("*.csv"))
print("\nCSV files found:")
if not csv_files:
    print("No CSV files found.")
else:
    for file in csv_files:
        print(" -", file.name)

# ============================================================
# LOAD SALES DATA
# ============================================================

sales_file = DATA_DIR / "sales.csv"

if sales_file.exists():

    sales = pd.read_csv(
        sales_file,
        encoding="latin1"
    )

    print("\nSales dataset loaded successfully")
    print("Rows:", len(sales))
    print("Columns:", len(sales.columns))

else:

    print("\nWARNING: sales.csv not found")


# ============================================================
# LOAD CUSTOMER DATA
# ============================================================

customers_file = DATA_DIR / "customers.csv"

if customers_file.exists():

    customers = pd.read_csv(
        customers_file,
        encoding="latin1"
    )

    print("\nCustomer dataset loaded successfully")
    print("Rows:", len(customers))
    print("Columns:", len(customers.columns))

else:

    print("\nWARNING: customers.csv not found")


# ============================================================
# LOAD REVIEWS DATA
# ============================================================
reviews_file = DATA_DIR / "reviews.csv"
if reviews_file.exists():
    reviews = pd.read_csv(reviews_file,encoding="latin1" )
    print("\nReviews dataset loaded successfully")
    print("Rows:", len(reviews))
    print("Columns:", len(reviews.columns))
else:
    print("\nWARNING: reviews.csv not found")
    print("Review dataset will be skipped.")
# ============================================================
# FINISHED
# ============================================================
print("\n===================================")
print("DATASET TEST COMPLETED")
print("===================================")