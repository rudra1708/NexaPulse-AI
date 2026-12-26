# ============================================================
# recommendation_service.py
# NexaPulse AI - Feature 6
# AI Business Recommendation Service
# ============================================================

import os
from pathlib import Path
import sqlite3

import pandas as pd


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATABASE_PATH = BASE_DIR / "nexapulse.db"


# ============================================================
# LOAD CUSTOMER DATA
# ============================================================

def load_customer_data():

    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DATABASE_PATH}"
        )

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    try:

        df = pd.read_sql_query(
            "SELECT * FROM customers",
            connection
        )

    finally:

        connection.close()

    if df.empty:
        raise ValueError(
            "Customers table contains no data."
        )

    return df


# ============================================================
# PREPARE CUSTOMER DATA
# ============================================================

def prepare_customer_data():

    df = load_customer_data()

    # Convert numeric columns
    for column in [
        "tenure",
        "MonthlyCharges",
        "TotalCharges"
    ]:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

    return df


# ============================================================
# BUSINESS KPI CALCULATION
# ============================================================

def calculate_business_kpis():

    df = prepare_customer_data()

    total_customers = len(df)

    churned_customers = 0

    if "Churn" in df.columns:

        churned_customers = int(
            (
                df["Churn"]
                .astype(str)
                .str.lower()
                == "yes"
            ).sum()
        )

    active_customers = (
        total_customers -
        churned_customers
    )

    churn_rate = (
        churned_customers /
        total_customers *
        100
        if total_customers
        else 0
    )

    average_tenure = (
        df["tenure"].mean()
        if "tenure" in df.columns
        else 0
    )

    average_monthly_charges = (
        df["MonthlyCharges"].mean()
        if "MonthlyCharges" in df.columns
        else 0
    )

    average_total_charges = (
        df["TotalCharges"].mean()
        if "TotalCharges" in df.columns
        else 0
    )

    return {
        "total_customers": int(
            total_customers
        ),

        "active_customers": int(
            active_customers
        ),

        "churned_customers": int(
            churned_customers
        ),

        "churn_rate": round(
            churn_rate,
            2
        ),

        "average_tenure": round(
            float(average_tenure or 0),
            2
        ),

        "average_monthly_charges": round(
            float(
                average_monthly_charges or 0
            ),
            2
        ),

        "average_total_charges": round(
            float(
                average_total_charges or 0
            ),
            2
        )
    }


# ============================================================
# CONTRACT ANALYSIS
# ============================================================

def analyze_contract_churn():

    df = prepare_customer_data()

    if not all(
        column in df.columns
        for column in [
            "Contract",
            "Churn"
        ]
    ):

        return pd.DataFrame()

    result = (
        df.groupby("Contract")
        .agg(
            Customers=(
                "customerID",
                "count"
            ),

            Churned=(
                "Churn",
                lambda x: (
                    x.astype(str)
                    .str.lower()
                    == "yes"
                ).sum()
            )
        )
        .reset_index()
    )

    result["ChurnRate"] = (
        result["Churned"] /
        result["Customers"] *
        100
    )

    result["ChurnRate"] = (
        result["ChurnRate"]
        .round(2)
    )

    return result


# ============================================================
# INTERNET SERVICE ANALYSIS
# ============================================================

def analyze_internet_service_churn():

    df = prepare_customer_data()

    if not all(
        column in df.columns
        for column in [
            "InternetService",
            "Churn"
        ]
    ):

        return pd.DataFrame()

    result = (
        df.groupby("InternetService")
        .agg(
            Customers=(
                "customerID",
                "count"
            ),

            Churned=(
                "Churn",
                lambda x: (
                    x.astype(str)
                    .str.lower()
                    == "yes"
                ).sum()
            )
        )
        .reset_index()
    )

    result["ChurnRate"] = (
        result["Churned"] /
        result["Customers"] *
        100
    )

    result["ChurnRate"] = (
        result["ChurnRate"]
        .round(2)
    )

    return result


# ============================================================
# PAYMENT METHOD ANALYSIS
# ============================================================

def analyze_payment_method_churn():

    df = prepare_customer_data()

    if not all(
        column in df.columns
        for column in [
            "PaymentMethod",
            "Churn"
        ]
    ):

        return pd.DataFrame()

    result = (
        df.groupby("PaymentMethod")
        .agg(
            Customers=(
                "customerID",
                "count"
            ),

            Churned=(
                "Churn",
                lambda x: (
                    x.astype(str)
                    .str.lower()
                    == "yes"
                ).sum()
            )
        )
        .reset_index()
    )

    result["ChurnRate"] = (
        result["Churned"] /
        result["Customers"] *
        100
    )

    result["ChurnRate"] = (
        result["ChurnRate"]
        .round(2)
    )

    return result


# ============================================================
# HIGH-RISK CONTRACT
# ============================================================

def get_highest_risk_contract():

    df = analyze_contract_churn()

    if df.empty:
        return None

    row = df.loc[
        df["ChurnRate"].idxmax()
    ]

    return {
        "contract": row["Contract"],
        "churn_rate": float(
            row["ChurnRate"]
        ),
        "customers": int(
            row["Customers"]
        )
    }


# ============================================================
# HIGH-RISK INTERNET SERVICE
# ============================================================

def get_highest_risk_internet_service():

    df = analyze_internet_service_churn()

    if df.empty:
        return None

    row = df.loc[
        df["ChurnRate"].idxmax()
    ]

    return {
        "internet_service":
            row["InternetService"],

        "churn_rate":
            float(row["ChurnRate"]),

        "customers":
            int(row["Customers"])
    }


# ============================================================
# HIGH-RISK PAYMENT METHOD
# ============================================================

def get_highest_risk_payment_method():

    df = analyze_payment_method_churn()

    if df.empty:
        return None

    row = df.loc[
        df["ChurnRate"].idxmax()
    ]

    return {
        "payment_method":
            row["PaymentMethod"],

        "churn_rate":
            float(row["ChurnRate"]),

        "customers":
            int(row["Customers"])
    }


# ============================================================
# BUSINESS RISK LEVEL
# ============================================================

def calculate_business_risk():

    kpis = calculate_business_kpis()

    churn_rate = kpis["churn_rate"]

    if churn_rate >= 30:

        return "High"

    elif churn_rate >= 20:

        return "Medium"

    return "Low"


# ============================================================
# RULE-BASED RECOMMENDATIONS
# ============================================================

def generate_recommendations():

    kpis = calculate_business_kpis()

    recommendations = []


    # --------------------------------------------------------
    # CHURN
    # --------------------------------------------------------

    if kpis["churn_rate"] >= 25:

        recommendations.append({
            "title":
                "Prioritize Customer Retention",

            "reason":
                (
                    f"Current churn rate is "
                    f"{kpis['churn_rate']:.2f}%."
                ),

            "action":
                (
                    "Identify high-risk customers and "
                    "launch targeted retention campaigns."
                ),

            "priority":
                "High",

            "kpi":
                "Churn Rate"
        })

    else:

        recommendations.append({
            "title":
                "Monitor Customer Retention",

            "reason":
                (
                    f"Current churn rate is "
                    f"{kpis['churn_rate']:.2f}%."
                ),

            "action":
                (
                    "Monitor churn trends and identify "
                    "early warning signals."
                ),

            "priority":
                "Medium",

            "kpi":
                "Churn Rate"
        })


    # --------------------------------------------------------
    # CONTRACT
    # --------------------------------------------------------

    contract = (
        get_highest_risk_contract()
    )

    if contract:

        recommendations.append({
            "title":
                "Improve High-Risk Contract Retention",

            "reason":
                (
                    f"{contract['contract']} customers "
                    f"have the highest contract-level "
                    f"churn rate of "
                    f"{contract['churn_rate']:.2f}%."
                ),

            "action":
                (
                    "Provide targeted incentives, "
                    "upgrade options, and personalized "
                    "retention offers."
                ),

            "priority":
                "High",

            "kpi":
                "Contract Churn Rate"
        })


    # --------------------------------------------------------
    # INTERNET SERVICE
    # --------------------------------------------------------

    internet = (
        get_highest_risk_internet_service()
    )

    if internet:

        recommendations.append({
            "title":
                "Investigate High-Risk Internet Service",

            "reason":
                (
                    f"{internet['internet_service']} "
                    f"customers have the highest service "
                    f"churn rate of "
                    f"{internet['churn_rate']:.2f}%."
                ),

            "action":
                (
                    "Investigate service quality, pricing, "
                    "technical support, and customer complaints."
                ),

            "priority":
                "High",

            "kpi":
                "Service Churn Rate"
        })


    # --------------------------------------------------------
    # PAYMENT METHOD
    # --------------------------------------------------------

    payment = (
        get_highest_risk_payment_method()
    )

    if payment:

        recommendations.append({
            "title":
                "Review High-Risk Payment Segment",

            "reason":
                (
                    f"{payment['payment_method']} shows "
                    f"the highest payment-method churn rate "
                    f"of {payment['churn_rate']:.2f}%."
                ),

            "action":
                (
                    "Investigate payment friction and "
                    "consider alternative payment options."
                ),

            "priority":
                "Medium",

            "kpi":
                "Payment Method Churn"
        })


    # --------------------------------------------------------
    # TENURE
    # --------------------------------------------------------

    if kpis["average_tenure"] < 30:

        recommendations.append({
            "title":
                "Strengthen Early Customer Engagement",

            "reason":
                (
                    f"Average tenure is "
                    f"{kpis['average_tenure']:.2f} months."
                ),

            "action":
                (
                    "Improve onboarding, early support, "
                    "and first-year loyalty programs."
                ),

            "priority":
                "Medium",

            "kpi":
                "Average Tenure"
        })

    else:

        recommendations.append({
            "title":
                "Increase Customer Lifetime Value",

            "reason":
                (
                    f"Average tenure is "
                    f"{kpis['average_tenure']:.2f} months."
                ),

            "action":
                (
                    "Use loyalty programs, cross-selling, "
                    "and personalized offers."
                ),

            "priority":
                "Medium",

            "kpi":
                "Customer Lifetime Value"
        })


    return recommendations


# ============================================================
# BUILD AI CONTEXT
# ============================================================

def build_ai_context():

    kpis = calculate_business_kpis()

    contract = (
        get_highest_risk_contract()
    )

    internet = (
        get_highest_risk_internet_service()
    )

    payment = (
        get_highest_risk_payment_method()
    )

    context = {
        "kpis": kpis,
        "business_risk": calculate_business_risk(),
        "highest_risk_contract": contract,
        "highest_risk_internet_service": internet,
        "highest_risk_payment_method": payment
    }

    return context


# ============================================================
# GEMINI RECOMMENDATION
# ============================================================

def generate_ai_recommendation(
    question
):

    try:

        from dotenv import load_dotenv
        from google import genai

    except ImportError:

        return {
            "status": "error",
            "message":
                (
                    "Gemini dependencies are not installed."
                )
        }


    load_dotenv(
        BASE_DIR.parent / ".env"
    )

    api_key = os.getenv(
        "GEMINI_API_KEY"
    )

    if not api_key:

        return {
            "status": "error",
            "message":
                "GEMINI_API_KEY not found in .env."
        }


    try:

        client = genai.Client(
            api_key=api_key
        )

        context = build_ai_context()

        prompt = f"""
You are NexaPulse AI, an enterprise business
recommendation assistant.

Answer the user's exact question using ONLY the
business data supplied below.

USER QUESTION:
{question}

BUSINESS DATA:
{context}

STRICT RULES:
- Do not invent statistics.
- Do not modify database values.
- Do not assume unavailable columns.
- Do not create fake business results.
- Focus only on the user's question.
- Give practical and implementable recommendations.

Return:

Recommendation:
Why This Matters:
Recommended Actions:
KPI to Monitor:
Priority:
Risk:
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return {
            "status": "success",
            "answer": response.text
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }


# ============================================================
# COMPLETE BUSINESS ANALYSIS
# ============================================================

def get_complete_recommendation_analysis():

    return {
        "kpis":
            calculate_business_kpis(),

        "business_risk":
            calculate_business_risk(),

        "contract_analysis":
            analyze_contract_churn(),

        "internet_service_analysis":
            analyze_internet_service_churn(),

        "payment_method_analysis":
            analyze_payment_method_churn(),

        "recommendations":
            generate_recommendations()
    }