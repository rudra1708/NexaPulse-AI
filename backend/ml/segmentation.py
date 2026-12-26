import sqlite3
from pathlib import Path

import pandas as pd
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = BASE_DIR / "nexapulse.db"

MODEL_DIR = BASE_DIR / "ml_models"
MODEL_DIR.mkdir(exist_ok=True)

MODEL_PATH = MODEL_DIR / "customer_segmentation.pkl"


# ============================================================
# LOAD CUSTOMER DATA
# ============================================================

def load_customer_data():

    connection = sqlite3.connect(DATABASE_PATH)

    query = """
        SELECT
            customerID,
            tenure,
            MonthlyCharges,
            TotalCharges
        FROM customers
    """

    df = pd.read_sql_query(
        query,
        connection
    )

    connection.close()

    return df


# ============================================================
# TRAIN SEGMENTATION MODEL
# ============================================================

def train_segmentation():

    print("Loading customer data...")

    df = load_customer_data()

    print("Total customers:", len(df))

    # --------------------------------------------------------
    # Convert TotalCharges to numeric
    # --------------------------------------------------------

    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

    # --------------------------------------------------------
    # Remove missing values
    # --------------------------------------------------------

    df = df.dropna(
        subset=[
            "tenure",
            "MonthlyCharges",
            "TotalCharges"
        ]
    )

    # --------------------------------------------------------
    # Select features
    # --------------------------------------------------------

    features = [
        "tenure",
        "MonthlyCharges",
        "TotalCharges"
    ]

    X = df[features]

    # --------------------------------------------------------
    # Scale features
    # --------------------------------------------------------

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    # --------------------------------------------------------
    # K-Means
    # --------------------------------------------------------

    model = KMeans(
        n_clusters=4,
        random_state=42,
        n_init=10
    )

    clusters = model.fit_predict(
        X_scaled
    )

    # --------------------------------------------------------
    # Add cluster to dataframe
    # --------------------------------------------------------

    df["segment"] = clusters

    # --------------------------------------------------------
    # Display results
    # --------------------------------------------------------

    print("\n==============================")
    print("CUSTOMER SEGMENTS")
    print("==============================")

    print(
        df["segment"].value_counts().sort_index()
    )

    print("\nSegment averages:")

    print(
        df.groupby("segment")[features]
        .mean()
        .round(2)
    )

    # --------------------------------------------------------
    # Save model
    # --------------------------------------------------------

    joblib.dump(
        {
            "model": model,
            "scaler": scaler,
            "features": features
        },
        MODEL_PATH
    )

    print("\nSegmentation model saved:")
    print(MODEL_PATH)

    return df


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":

    train_segmentation()