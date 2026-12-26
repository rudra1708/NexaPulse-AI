from fastapi import APIRouter, HTTPException
import joblib
import sqlite3
import pandas as pd
from pathlib import Path


router = APIRouter(
    prefix="/ml",
    tags=["Machine Learning"]
)


BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = BASE_DIR / "nexapulse.db"

MODEL_PATH = (
    BASE_DIR /
    "ml_models" /
    "churn_model.pkl"
)


# ============================================================
# LOAD MODEL
# ============================================================

try:
    churn_model = joblib.load(MODEL_PATH)
except Exception:
    churn_model = None


# ============================================================
# CUSTOMER CHURN PREDICTION
# ============================================================

@router.get("/churn/{customer_id}")
def predict_churn(customer_id: str):

    if churn_model is None:
        raise HTTPException(
            status_code=500,
            detail="Churn model not found"
        )

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    query = """
        SELECT *
        FROM customers
        WHERE customerID = ?
    """

    df = pd.read_sql_query(
        query,
        connection,
        params=(customer_id,)
    )

    connection.close()

    if df.empty:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    # Save ID for response
    customer_id_value = df["customerID"].iloc[0]

    # Remove target and ID
    X = df.drop(
        columns=[
            "Churn",
            "customerID"
        ]
    )

    # Convert TotalCharges
    X["TotalCharges"] = pd.to_numeric(
        X["TotalCharges"],
        errors="coerce"
    )

    # Prediction
    prediction = churn_model.predict(X)[0]

    probability = churn_model.predict_proba(X)[0][1]

    # Risk level
    if probability >= 0.70:
        risk_level = "High"

    elif probability >= 0.40:
        risk_level = "Medium"

    else:
        risk_level = "Low"

    return {
        "customer_id": customer_id_value,
        "prediction": "Yes" if prediction == 1 else "No",
        "churn_probability": round(
            float(probability),
            4
        ),
        "risk_level": risk_level
    }
   # ============================================================
# SENTIMENT ANALYSIS
# ============================================================

@router.get("/sentiment/{tweet_id}")
def analyze_sentiment(tweet_id: int):

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    query = """
        SELECT tweet_id, text
        FROM reviews
        WHERE tweet_id = ?
    """

    df = pd.read_sql_query(
        query,
        connection,
        params=(tweet_id,)
    )

    connection.close()

    if df.empty:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    review_text = df["text"].iloc[0]

    if pd.isna(review_text) or not str(review_text).strip():
        raise HTTPException(
            status_code=400,
            detail="Review text is empty"
        )

    review_text = str(review_text)

    # Basic sentiment calculation
    positive_words = [
        "good",
        "great",
        "excellent",
        "happy",
        "love",
        "amazing",
        "best"
    ]

    negative_words = [
        "bad",
        "poor",
        "terrible",
        "hate",
        "worst",
        "awful",
        "problem"
    ]

    text_lower = review_text.lower()

    positive_score = sum(
        word in text_lower
        for word in positive_words
    )

    negative_score = sum(
        word in text_lower
        for word in negative_words
    )

    if positive_score > negative_score:
        sentiment = "Positive"

    elif negative_score > positive_score:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return {
        "tweet_id": tweet_id,
        "text": review_text,
        "sentiment": sentiment
    }