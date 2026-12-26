import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_customers():
    return pd.read_csv(DATA_DIR / "customers.csv")


def load_sales():
    return pd.read_csv(DATA_DIR / "sales.csv")


def load_reviews():
    return pd.read_csv(DATA_DIR / "reviews.csv")