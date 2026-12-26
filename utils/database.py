import sqlite3
from pathlib import Path
import pandas as pd


# ============================================================
# DATABASE PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "nexapulse.db"


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():

    connection = sqlite3.connect(
        DB_PATH
    )

    return connection


# ============================================================
# GET DATA FROM DATABASE
# ============================================================

def get_data(table_name):

    connection = get_connection()

    query = f"SELECT * FROM [{table_name}]"

    df = pd.read_sql_query(
        query,
        connection
    )

    connection.close()

    return df


# ============================================================
# GET CUSTOMERS
# ============================================================

def get_customers():

    return get_data("customers")


# ============================================================
# GET SALES
# ============================================================

def get_sales():

    return get_data("sales")


# ============================================================
# GET REVIEWS
# ============================================================

def get_reviews():

    return get_data("reviews")