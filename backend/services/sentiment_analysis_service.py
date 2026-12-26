import pandas as pd

from pathlib import Path
from sqlalchemy import create_engine

from transformers import pipeline


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATABASE_PATH = BASE_DIR / "nexapulse.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


# ============================================================
# SENTIMENT MODEL
# ============================================================

sentiment_pipeline = pipeline(
    "sentiment-analysis"
)


# ============================================================
# LOAD REVIEWS
# ============================================================

def load_reviews():

    query = """
        SELECT *
        FROM reviews
    """

    df = pd.read_sql(
        query,
        engine
    )

    return df


# ============================================================
# FIND REVIEW TEXT COLUMN
# ============================================================

def find_text_column(df):

    possible_columns = [
        "review",
        "review_text",
        "text",
        "comment",
        "feedback",
        "content",
        "message"
    ]

    for column in possible_columns:

        if column in df.columns:
            return column

    return None


# ============================================================
# ANALYZE SINGLE REVIEW
# ============================================================

def analyze_sentiment(text):

    if not text:
        return {
            "sentiment": "Unknown",
            "confidence": 0
        }

    result = sentiment_pipeline(
        str(text)
    )[0]

    return {
        "sentiment": result["label"],
        "confidence": round(
            result["score"] * 100,
            2
        )
    }


# ============================================================
# ANALYZE ALL REVIEWS
# ============================================================

def analyze_all_reviews():

    df = load_reviews()

    text_column = find_text_column(df)

    if not text_column:

        raise ValueError(
            "No review text column found in reviews table."
        )

    sentiments = []

    confidences = []

    for text in df[text_column]:

        result = analyze_sentiment(text)

        sentiments.append(
            result["sentiment"]
        )

        confidences.append(
            result["confidence"]
        )

    df["Sentiment"] = sentiments

    df["Confidence"] = confidences

    return df


# ============================================================
# SENTIMENT SUMMARY
# ============================================================

def get_sentiment_summary():

    df = analyze_all_reviews()

    summary = (
        df["Sentiment"]
        .value_counts()
        .reset_index()
    )

    summary.columns = [
        "Sentiment",
        "Count"
    ]

    return summary


# ============================================================
# SENTIMENT PERCENTAGE
# ============================================================

def get_sentiment_percentage():

    df = analyze_all_reviews()

    total = len(df)

    if total == 0:
        return {}

    summary = (
        df["Sentiment"]
        .value_counts()
        / total
        * 100
    )

    return {
        sentiment: round(
            percentage,
            2
        )
        for sentiment, percentage
        in summary.items()
    }


# ============================================================
# POSITIVE REVIEWS
# ============================================================

def get_positive_reviews():

    df = analyze_all_reviews()

    return df[
        df["Sentiment"].str.upper()
        .isin([
            "POSITIVE",
            "LABEL_1"
        ])
    ]


# ============================================================
# NEGATIVE REVIEWS
# ============================================================

def get_negative_reviews():

    df = analyze_all_reviews()

    return df[
        df["Sentiment"].str.upper()
        .isin([
            "NEGATIVE",
            "LABEL_0"
        ])
    ]


# ============================================================
# AVERAGE SENTIMENT CONFIDENCE
# ============================================================

def get_average_confidence():

    df = analyze_all_reviews()

    if df.empty:
        return 0

    return round(
        df["Confidence"].mean(),
        2
    )


# ============================================================
# BUSINESS INSIGHTS
# ============================================================

def generate_sentiment_insights():

    percentages = get_sentiment_percentage()

    positive = percentages.get(
        "POSITIVE",
        0
    )

    negative = percentages.get(
        "NEGATIVE",
        0
    )

    neutral = percentages.get(
        "NEUTRAL",
        0
    )

    insights = []

    if positive > negative:

        insights.append(
            f"Customer sentiment is predominantly positive "
            f"with {positive}% positive feedback."
        )

    elif negative > positive:

        insights.append(
            f"Negative customer sentiment is higher than "
            f"positive sentiment at {negative}%."
        )

    else:

        insights.append(
            "Customer sentiment requires further analysis."
        )

    if negative >= 30:

        insights.append(
            "A significant level of negative feedback "
            "should be investigated for recurring issues."
        )

    if positive >= 60:

        insights.append(
            "Strong positive sentiment indicates generally "
            "good customer experience."
        )

    if neutral:

        insights.append(
            f"{neutral}% of reviews are classified as neutral."
        )

    return insights