import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]

DB_PATH = BASE_DIR / "nexapulse.db"


db = sqlite3.connect(DB_PATH)


db.execute(
    """
    DROP VIEW IF EXISTS customer_analytics
    """
)


db.execute(
    """
    CREATE VIEW customer_analytics AS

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

        CASE

            WHEN TotalCharges IS NULL
                 OR TRIM(TotalCharges) = ''

            THEN 0

            ELSE CAST(
                TotalCharges AS REAL
            )

        END AS TotalCharges,

        Churn,

        CASE

            WHEN Churn = 'Yes'
            THEN 1

            ELSE 0

        END AS ChurnFlag

    FROM customers
    """
)


db.commit()


print(
    "customer_analytics view created successfully."
)


db.close()