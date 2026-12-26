import pandas as pd
from pathlib import Path

from database import engine


# ============================================================
# PROJECT PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"


# ============================================================
# CSV FILES
# ============================================================

customers_file = DATA_DIR / "customers.csv"
sales_file = DATA_DIR / "sales.csv"
reviews_file = DATA_DIR / "reviews.csv"


# ============================================================
# LOAD DATA
# ============================================================

print("Loading datasets...")


customers = pd.read_csv(
    customers_file,
    encoding="latin1"
)

sales = pd.read_csv(
    sales_file,
    encoding="latin1"
)

reviews= pd.read_csv(reviews_file,encoding="latin1")
#======================================================
# IMPORT INTO SQLITE
# ============================================================
customers.to_sql( "customers",con=engine,if_exists="replace",index=False)
sales.to_sql("sales",con=engine,if_exists="replace",index=False)
reviews.to_sql("reviews", con=engine,if_exists="replace",index=False)
print("===================================")
print("DATA IMPORT COMPLETED")
print("===================================")
print(f"Customers : {len(customers)}")
print(f"Sales     : {len(sales)}")
print(f"Reviews : {len(reviews)}")
print(f"\nDatabase created at:\n{engine.url.database}")