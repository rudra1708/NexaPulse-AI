import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "nexapulse.db"

db = sqlite3.connect(DB_PATH)

# Remove old table if it exists
db.execute("""
DROP TABLE IF EXISTS powerbi_customer_analytics
""")

# Create Power BI table
db.execute("""
CREATE TABLE powerbi_customer_analytics (
    customerID TEXT,
    gender TEXT,
    SeniorCitizen INTEGER,
    Partner TEXT,
    Dependents TEXT,
    tenure INTEGER,
    PhoneService TEXT,
    MultipleLines TEXT,
    InternetService TEXT,
    OnlineSecurity TEXT,
    OnlineBackup TEXT,
    DeviceProtection TEXT,
    TechSupport TEXT,
    StreamingTV TEXT,
    StreamingMovies TEXT,
    Contract TEXT,
    PaperlessBilling TEXT,
    PaymentMethod TEXT,
    MonthlyCharges REAL,
    TotalCharges REAL,
    Churn TEXT,
    ChurnFlag INTEGER
)
""")

# Copy and clean customer data
db.execute("""
INSERT INTO powerbi_customer_analytics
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

    CAST(MonthlyCharges AS REAL),

    CASE
        WHEN TotalCharges IS NULL
             OR TRIM(TotalCharges) = ''
        THEN 0
        ELSE CAST(TotalCharges AS REAL)
    END,

    Churn,

    CASE
        WHEN Churn = 'Yes'
        THEN 1
        ELSE 0
    END

FROM customers
""")

db.commit()

# Verify
count = db.execute("""
SELECT COUNT(*)
FROM powerbi_customer_analytics
""").fetchone()[0]

print("=" * 50)
print("POWER BI TABLE CREATED")
print("=" * 50)
print("Database:", DB_PATH)
print("Table: powerbi_customer_analytics")
print("Rows:", count)

db.close()