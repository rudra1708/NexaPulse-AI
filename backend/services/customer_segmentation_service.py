import pandas as pd

from pathlib import Path
from sqlalchemy import create_engine
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


# ============================================================
# DATABASE
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATABASE_PATH = BASE_DIR / "nexapulse.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


# ============================================================
# LOAD CUSTOMER DATA
# ============================================================

def load_customer_data():

    query = """
        SELECT
            customerID,
            tenure,
            MonthlyCharges,
            TotalCharges
        FROM customers
    """

    df = pd.read_sql(query, engine)

    return df


# ============================================================
# PREPARE DATA
# ============================================================

def prepare_segmentation_data():

    df = load_customer_data()

    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

    df = df.dropna(
        subset=[
            "tenure",
            "MonthlyCharges",
            "TotalCharges"
        ]
    )

    features = [
        "tenure",
        "MonthlyCharges",
        "TotalCharges"
    ]

    X = df[features]

    return df, X, features


# ============================================================
# CUSTOMER SEGMENTATION
# ============================================================

def perform_segmentation(n_clusters=4):

    df, X, features = prepare_segmentation_data()

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    model = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    df["Segment"] = model.fit_predict(X_scaled)

    return df, model, scaler, features


# ============================================================
# SEGMENT SUMMARY
# ============================================================

def get_segment_summary(n_clusters=4):

    df, model, scaler, features = perform_segmentation(
        n_clusters
    )

    summary = (
        df.groupby("Segment")
        .agg(
            Customers=("customerID", "count"),
            Average_Tenure=("tenure", "mean"),
            Average_MonthlyCharges=(
                "MonthlyCharges",
                "mean"
            ),
            Average_TotalCharges=(
                "TotalCharges",
                "mean"
            )
        )
        .reset_index()
    )

    summary["Average_Tenure"] = summary[
        "Average_Tenure"
    ].round(2)

    summary["Average_MonthlyCharges"] = summary[
        "Average_MonthlyCharges"
    ].round(2)

    summary["Average_TotalCharges"] = summary[
        "Average_TotalCharges"
    ].round(2)

    return summary


# ============================================================
# SEGMENT DISTRIBUTION
# ============================================================

def get_segment_distribution(n_clusters=4):

    df, _, _, _ = perform_segmentation(
        n_clusters
    )

    distribution = (
        df["Segment"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    distribution.columns = [
        "Segment",
        "Customers"
    ]

    return distribution


# ============================================================
# GET CUSTOMERS BY SEGMENT
# ============================================================

def get_customers_by_segment(
    segment,
    n_clusters=4
):

    df, _, _, _ = perform_segmentation(
        n_clusters
    )

    result = df[
        df["Segment"] == segment
    ].copy()

    return result


# ============================================================
# CUSTOMER SEGMENT
# ============================================================

def get_customer_segment(
    customer_id,
    n_clusters=4
):

    df, _, _, _ = perform_segmentation(
        n_clusters
    )

    result = df[
        df["customerID"] == customer_id
    ]

    if result.empty:
        return None

    return result.iloc[0].to_dict()


# ============================================================
# BUSINESS INSIGHTS
# ============================================================

def generate_segmentation_insights(
    n_clusters=4
):

    summary = get_segment_summary(
        n_clusters
    )

    insights = []

    largest_segment = summary.loc[
        summary["Customers"].idxmax()
    ]

    highest_value_segment = summary.loc[
        summary["Average_TotalCharges"].idxmax()
    ]

    highest_charge_segment = summary.loc[
        summary["Average_MonthlyCharges"].idxmax()
    ]

    insights.append(
        f"Segment {int(largest_segment['Segment'])} "
        f"contains the largest customer group with "
        f"{int(largest_segment['Customers'])} customers."
    )

    insights.append(
        f"Segment {int(highest_value_segment['Segment'])} "
        f"has the highest average total customer value "
        f"of {highest_value_segment['Average_TotalCharges']:.2f}."
    )

    insights.append(
        f"Segment {int(highest_charge_segment['Segment'])} "
        f"has the highest average monthly charges "
        f"of {highest_charge_segment['Average_MonthlyCharges']:.2f}."
    )

    return insights