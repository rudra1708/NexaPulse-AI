import sqlite3
import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATABASE_DIR = BASE_DIR / "database"
DATABASE_DIR.mkdir(exist_ok=True)
DB_PATH = DATABASE_DIR / "nexapulse.db"


# ============================================================
# CONNECT DATABASE
# ============================================================

connection = sqlite3.connect(DB_PATH)


print("=" * 60)
print("NexaPulse AI Database Setup")
print("=" * 60)


# ============================================================
# LOAD DATASETS
# ============================================================

sales_file = DATA_DIR / "clean_sales.csv"
reviews_file = DATA_DIR / "clean_reviews.csv"
customers_file = DATA_DIR / "clean_customers.csv"


# ============================================================
# SALES
# ============================================================

if sales_file.exists():

    sales = pd.read_csv(
        sales_file,
        encoding="latin1"
    )

    sales.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    print("\n✓ Sales table created")
    print("  Rows:", len(sales))

else:

    print("\n⚠ clean_sales.csv not found")


# ============================================================
# Reviews
# ============================================================

if reviews_file.exists():

    reviews = pd.read_csv(
        reviews_file,
        encoding="latin1"
    )

    reviews.to_sql(
        "reviews",
        connection,
        if_exists="replace",
        index=False
    )

    print("\n✓ Reviews table created")
    print("  Rows:", len(reviews))

else:

    print("\n⚠ clean_reviews.csv not found")


# ============================================================
# CUSTOMERS
# ============================================================

if customers_file.exists():

    customers = pd.read_csv(
        customers_file,
        encoding="latin1"
    )

    customers.to_sql(
        "customers",
        connection,
        if_exists="replace",
        index=False
    )

    print("\n✓ Customers table created")
    print("  Rows:", len(customers))

else:

    print("\n⚠ clean_customers.csv not found")


# ============================================================
# CHECK TABLES
# ============================================================

cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
""")

tables = cursor.fetchall()


print("\n" + "=" * 60)
print("DATABASE TABLES")
print("=" * 60)

for table in tables:

    print("✓", table[0])


# ============================================================
# CLOSE DATABASE
# ============================================================

connection.close()


print("\n" + "=" * 60)
print("DATABASE SETUP COMPLETED")
print("=" * 60)

print("\nDatabase:")
print(DB_PATH)