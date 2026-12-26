from pathlib import Path
import json
import pandas as pd

from evidently import Report
from evidently.presets import DataDriftPreset, DataSummaryPreset


BASE_DIR = Path(__file__).resolve().parents[2]

DB_PATH = BASE_DIR / "backend" / "nexapulse.db"

REPORT_DIR = BASE_DIR / "reports" / "monitoring"
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def load_customer_data():
    """
    Load customer data from NexaPulse SQLite database.
    """

    import sqlite3

    connection = sqlite3.connect(DB_PATH)

    query = """
        SELECT
            customerID,
            gender,
            SeniorCitizen,
            Partner,
            Dependents,
            tenure,
            PhoneService,
            MultipleLines,
            InternetService,
            OnlineSecurity,
            OnlineBackup,
            DeviceProtection,
            TechSupport,
            StreamingTV,
            StreamingMovies,
            Contract,
            PaperlessBilling,
            PaymentMethod,
            MonthlyCharges,
            TotalCharges,
            Churn
        FROM customers
    """

    df = pd.read_sql_query(query, connection)

    connection.close()

    return df


def prepare_data(df):
    """
    Prepare data for Evidently monitoring.
    """

    df = df.copy()

    # Remove customer identifier
    if "customerID" in df.columns:
        df = df.drop(columns=["customerID"])

    # Convert TotalCharges to numeric
    if "TotalCharges" in df.columns:
        df["TotalCharges"] = pd.to_numeric(
            df["TotalCharges"],
            errors="coerce"
        )

    # Convert churn into numeric flag
    if "Churn" in df.columns:
        df["ChurnFlag"] = (
            df["Churn"]
            .map({
                "Yes": 1,
                "No": 0
            })
            .fillna(0)
            .astype(int)
        )

        df = df.drop(columns=["Churn"])

    return df


def create_reference_and_current_data(df):
    """
    Create reference/current datasets.

    This is a demonstration setup.

    In production:
        reference = training data
        current = new incoming data
    """

    df = df.sample(
        frac=1,
        random_state=42
    ).reset_index(drop=True)

    midpoint = len(df) // 2

    reference_data = df.iloc[:midpoint].copy()

    current_data = df.iloc[midpoint:].copy()

    return reference_data, current_data


def run_monitoring():
    """
    Run Evidently data quality and drift monitoring.
    """

    df = load_customer_data()

    df = prepare_data(df)

    reference_data, current_data = (
        create_reference_and_current_data(df)
    )

    report = Report(
        metrics=[
            DataSummaryPreset(),
            DataDriftPreset()
        ]
    )

    snapshot = report.run(
        reference_data=reference_data,
        current_data=current_data
    )

    html_path = (
        REPORT_DIR /
        "nexapulse_ml_monitoring.html"
    )

    json_path = (
        REPORT_DIR /
        "nexapulse_ml_monitoring.json"
    )

    snapshot.save_html(str(html_path))

    # Save JSON snapshot
    try:
        snapshot.save_json(str(json_path))
    except Exception:
        # Some Evidently versions expose different
        # serialization APIs.
        json_path.write_text(
            json.dumps(
                {
                    "status": "completed",
                    "rows_reference": len(reference_data),
                    "rows_current": len(current_data),
                    "columns": list(df.columns)
                },
                indent=4
            ),
            encoding="utf-8"
        )

    return {
        "status": "success",
        "reference_rows": len(reference_data),
        "current_rows": len(current_data),
        "columns_checked": len(df.columns),
        "html_report": str(html_path),
        "json_report": str(json_path)
    }