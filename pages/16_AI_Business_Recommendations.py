
import sys
import os
import sqlite3
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
from backend.services.recommendation_service import (
    calculate_business_kpis,
    analyze_contract_churn,
    analyze_internet_service_churn,
    analyze_payment_method_churn,
    calculate_business_risk,
    generate_recommendations,
    generate_ai_recommendation,
    get_complete_recommendation_analysis
)

# Optional Gemini
try:
    from dotenv import load_dotenv
    from google import genai

    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False


# ============================================================
# PROJECT PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATABASE_PATH = BASE_DIR / "backend" / "nexapulse.db"

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="NexaPulse AI | Business Recommendations",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# SESSION STATE
# ============================================================

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

if "recommendations_generated" not in st.session_state:
    st.session_state.recommendations_generated = False
# ============================================================
# LOAD CSS
# ============================================================

def load_css():
    css_path = Path(__file__).parent.parent / "css" / "ai_business_recommendations.css"
    if css_path.exists():
        with open(css_path, "r", encoding="utf-8") as file:
            css = file.read()
        st.markdown(f"<style>{css}</style>",unsafe_allow_html=True)
    else:
        st.warning(f"Dashboard CSS not found: {css_path}")
load_css()



# ============================================================
# PAGE HEADER
# ============================================================

st.markdown(
    """
    <div class="page-header">

    <div class="page-title">
            AI <span> Business </span> Recommendations
    </div>

    <div class="page-subtitle">
            Convert customer analytics and business KPIs
            into actionable strategic recommendations.
    </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DATABASE CHECK
# ============================================================

if not DATABASE_PATH.exists():

    st.error(
        f"Database not found: {DATABASE_PATH}"
    )

    st.stop()


# ============================================================
# LOAD CUSTOMER DATA
# ============================================================

try:

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    customers_df = pd.read_sql_query(
        "SELECT * FROM customers",
        connection
    )

    connection.close()

except Exception as e:

    st.error(
        f"Unable to load customer data: {e}"
    )

    st.stop()


# ============================================================
# CHECK DATA
# ============================================================

if customers_df.empty:

    st.warning(
        "The customers table contains no data."
    )

    st.stop()


# ============================================================
# DATA PREPARATION
# ============================================================

customers_df["TotalCharges"] = pd.to_numeric(
    customers_df["TotalCharges"],
    errors="coerce"
)

customers_df["MonthlyCharges"] = pd.to_numeric(
    customers_df["MonthlyCharges"],
    errors="coerce"
)

customers_df["tenure"] = pd.to_numeric(
    customers_df["tenure"],
    errors="coerce"
)


# ============================================================
# CORE KPIs
# ============================================================

total_customers = len(
    customers_df
)

churned_customers = int(
    (
        customers_df["Churn"]
        .astype(str)
        .str.lower()
        == "yes"
    ).sum()
)

active_customers = (total_customers -churned_customers)
churn_rate = (churned_customers /total_customers *100 if total_customers else 0)
average_tenure = (customers_df["tenure"].mean())
average_monthly_charge = (customers_df["MonthlyCharges"].mean())
average_total_charge = (customers_df["TotalCharges"].mean())
# ============================================================
# BUSINESS RISK LEVEL
# ============================================================

if churn_rate >= 30:
    overall_risk = "High"
elif churn_rate >= 20:
    overall_risk = "Medium"
else:
    overall_risk = "Low"
# ============================================================
# STATUS
# ============================================================

st.markdown(
    """
    <span class="status-online">
        ● AI Recommendation Engine Ready
    </span>
    """,
    unsafe_allow_html=True
)
# ============================================================
# KPI SECTION
# ============================================================

st.markdown(
    """
    <div class="card-title"
         style="margin-top:20px;margin-bottom:14px;">
        Business Health Overview
    </div>
    """,
    unsafe_allow_html=True
)


k1, k2, k3, k4, k5 = st.columns(5)
with k1:

    st.markdown(
        f"""
        <div class="kpi-card">
        <div class="kpi-label">Total Customers</div>
        <div class="kpi-value">{total_customers:,}</div>
        <div class="kpi-description">Customer base</div>
        </div>
        """,
        unsafe_allow_html=True
    )
with k2:
    st.markdown(
        f"""
        <div class="kpi-card">
        <div class="kpi-label">Churn Rate</div>
        <div class="kpi-value">  {churn_rate:.2f}%</div>
        <div class="kpi-description">{churned_customers:,} churned customers</div>
        </div>
        """,
        unsafe_allow_html=True
    )


with k3:

    st.markdown(
        f"""
        <div class="kpi-card">
        <div class="kpi-label"> Active Customers</div>
        <div class="kpi-value">{active_customers:,}</div>
        <div class="kpi-description">Current customers</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with k4:

    st.markdown(
        f"""
        <div class="kpi-card">
        <div class="kpi-label">
                Avg. Monthly Charge
        </div>

        <div class="kpi-value">
                ${average_monthly_charge:.2f}
        </div>

        <div class="kpi-description">
                Average customer billing
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


with k5:

    st.markdown(
        f"""
        <div class="kpi-card">

        <div class="kpi-label">
                Business Risk
        </div>

        <div class="kpi-value">
                {overall_risk}
        </div>

        <div class="kpi-description">
                Based on churn rate
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# CHURN BY CONTRACT
# ============================================================

contract_df = (
    customers_df
    .groupby("Contract")
    .agg(
        Customers=("customerID", "count"),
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

contract_df["ChurnRate"] = (
    contract_df["Churned"] /
    contract_df["Customers"] *
    100
)


# ============================================================
# CHURN BY INTERNET SERVICE
# ============================================================

internet_df = (
    customers_df
    .groupby("InternetService")
    .agg(
        Customers=("customerID", "count"),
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

internet_df["ChurnRate"] = (
    internet_df["Churned"] /
    internet_df["Customers"] *
    100
)


# ============================================================
# ANALYTICS CHARTS
# ============================================================

chart1, chart2 = st.columns(
    2,
    gap="medium"
)


# ============================================================
# CONTRACT CHURN CHART
# ============================================================

with chart1:

    st.markdown(
        """
        <div class="card">

        <div class="card-title">
                Churn Risk by Contract
        </div>

        <div class="card-subtitle">
                Identify customer contract groups requiring
                retention attention.
        </div>
        </div>

        """,
        unsafe_allow_html=True
    )

    fig = px.bar(
        contract_df,
        x="Contract",
        y="ChurnRate",
        text=contract_df["ChurnRate"].round(1),
    )

    fig.update_traces(
        texttemplate="%{text}%",
        textposition="outside"
    )

    fig.update_layout(
        height=340,
        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20
        ),
        paper_bgcolor="#0b1828",
        plot_bgcolor="#0b1828",
        font=dict(
            color="#cbd5e1"
        ),
        xaxis=dict(
            title="Contract Type",
            showgrid=False
        ),
        yaxis=dict(
            title="Churn Rate (%)",
            gridcolor="#20384e"
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )


# ============================================================
# INTERNET SERVICE CHURN
# ============================================================

with chart2:

    st.markdown(
        """
        <div class="card">

        <div class="card-title">
                Churn Risk by Internet Service
        </div>

        <div class="card-subtitle">
                Compare churn behavior across service categories.
        </div>
        </div>

        """,
        unsafe_allow_html=True
    )

    fig = px.bar(
        internet_df,
        x="InternetService",
        y="ChurnRate",
        text=internet_df["ChurnRate"].round(1)
    )

    fig.update_traces(
        texttemplate="%{text}%",
        textposition="outside"
    )

    fig.update_layout(
        height=340,
        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20
        ),
        paper_bgcolor="#0b1828",
        plot_bgcolor="#0b1828",
        font=dict(
            color="#cbd5e1"
        ),
        xaxis=dict(
            title="Internet Service",
            showgrid=False
        ),
        yaxis=dict(
            title="Churn Rate (%)",
            gridcolor="#20384e"
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )


# ============================================================
# RULE-BASED RECOMMENDATIONS
# ============================================================

recommendations = []


# ------------------------------------------------------------
# Recommendation 1 - Churn
# ------------------------------------------------------------

if churn_rate >= 25:

    recommendations.append(
        {
            "title": "Prioritize Customer Retention",
            "text": (
                f"The current churn rate is "
                f"{churn_rate:.2f}%. Customer retention should "
                f"be treated as a high-priority business objective."
            ),
            "action": (
                "Create targeted retention campaigns for "
                "high-risk customers and monitor churn weekly."
            ),
            "priority": "High"
        }
    )

else:

    recommendations.append(
        {
            "title": "Maintain Customer Retention",
            "text": (
                f"The current churn rate is "
                f"{churn_rate:.2f}%. Continue monitoring "
                f"customer behavior to prevent future increases."
            ),
            "action": (
                "Track churn trends and proactively engage "
                "customers showing early risk signals."
            ),
            "priority": "Medium"
        }
    )


# ------------------------------------------------------------
# Recommendation 2 - Contract
# ------------------------------------------------------------

highest_contract = contract_df.loc[
    contract_df["ChurnRate"].idxmax()
]

recommendations.append(
    {
        "title": "Improve High-Risk Contract Retention",
        "text": (
            f"The {highest_contract['Contract']} contract "
            f"group has the highest observed churn rate of "
            f"{highest_contract['ChurnRate']:.2f}%."
        ),
        "action": (
            "Offer targeted retention incentives, contract "
            "upgrade options, or personalized engagement "
            "for this customer group."
        ),
        "priority": "High"
    }
)


# ------------------------------------------------------------
# Recommendation 3 - Internet Service
# ------------------------------------------------------------

highest_internet = internet_df.loc[
    internet_df["ChurnRate"].idxmax()
]

recommendations.append(
    {
        "title": "Investigate High-Risk Service Category",
        "text": (
            f"The {highest_internet['InternetService']} "
            f"internet-service group shows the highest churn "
            f"rate at {highest_internet['ChurnRate']:.2f}%."
        ),
        "action": (
            "Investigate service quality, pricing, support "
            "issues, and customer complaints within this group."
        ),
        "priority": "High"
    }
)


# ------------------------------------------------------------
# Recommendation 4 - Tenure
# ------------------------------------------------------------

if average_tenure < 30:

    recommendations.append(
        {
            "title": "Strengthen Early Customer Engagement",
            "text": (
                f"Average customer tenure is "
                f"{average_tenure:.2f} months, indicating "
                f"an opportunity to improve early-stage retention."
            ),
            "action": (
                "Introduce onboarding campaigns, early loyalty "
                "offers, and proactive customer support."
            ),
            "priority": "Medium"
        }
    )

else:

    recommendations.append(
        {
            "title": "Leverage Customer Loyalty",
            "text": (
                f"Average customer tenure is "
                f"{average_tenure:.2f} months."
            ),
            "action": (
                "Use loyalty programs and personalized offers "
                "to increase lifetime customer value."
            ),
            "priority": "Medium"
        }
    )


# ------------------------------------------------------------
# Recommendation 5 - Revenue
# ------------------------------------------------------------

recommendations.append(
    {
        "title": "Increase Customer Lifetime Value",
        "text": (
            f"Average total customer charges are "
            f"${average_total_charge:.2f}."
        ),
        "action": (
            "Identify opportunities for cross-selling, "
            "service upgrades, and personalized packages."
        ),
        "priority": "Medium"
    }
)


# ============================================================
# RECOMMENDATION SECTION
# ============================================================

st.markdown(
    """
    <div class="card">

    <div class="card-title">
            AI-Driven Business Recommendations
    </div>

    <div class="card-subtitle">
            Recommended actions derived from actual customer
            analytics and business KPIs.
    </div>
    </div>

    """,
    unsafe_allow_html=True
)


for recommendation in recommendations:

    priority = recommendation["priority"]

    if priority == "High":

        priority_html = (
            '<span class="priority-high">'
            'HIGH PRIORITY'
            '</span>'
        )

    elif priority == "Medium":

        priority_html = (
            '<span class="priority-medium">'
            'MEDIUM PRIORITY'
            '</span>'
        )

    else:

        priority_html = (
            '<span class="priority-low">'
            'LOW PRIORITY'
            '</span>'
        )

    st.markdown(
        f"""
        <div class="recommendation-card">

        <div class="recommendation-title">
                {recommendation["title"]}
        </div>

        <div style="margin-bottom:8px;">
                {priority_html}
        </div>

        <div class="recommendation-text">
                {recommendation["text"]}
        </div>

        <div class="recommendation-action">
                <b>Recommended Action:</b>
                {recommendation["action"]}
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


st.markdown(
    "</div>",
    unsafe_allow_html=True
)


# ============================================================
# GEMINI AI RECOMMENDATIONS
# ============================================================

st.markdown(
    """
    <div class="card">

    <div class="card-title">
            Gemini Strategic Advisor
    </div>

    <div class="card-subtitle">
            Ask Gemini to interpret the actual NexaPulse AI
            business metrics and suggest strategic actions.
    </div>
    </div>
    """,
    unsafe_allow_html=True
)


business_question = st.text_area(
    "Business question",
    placeholder=(
        "Example: How can we reduce churn among high-risk "
        "customers?"
    ),
    height=100
)


if st.button(
    "Generate AI Recommendation",
    use_container_width=True
):

    if not business_question.strip():

        st.warning(
            "Please enter a business question."
        )

    elif not GEMINI_AVAILABLE:

        st.warning(
            "Gemini dependencies are not installed."
        )

    else:

        try:

            load_dotenv(
                BASE_DIR / ".env"
            )

            api_key = os.getenv(
                "GEMINI_API_KEY"
            )

            if not api_key:

                st.warning(
                    "GEMINI_API_KEY was not found in .env."
                )

            else:

                client = genai.Client(
                    api_key=api_key
                )

                context = f"""
NexaPulse AI Business Data

Total Customers: {total_customers}
Churned Customers: {churned_customers}
Active Customers: {active_customers}
Churn Rate: {churn_rate:.2f}%
Average Tenure: {average_tenure:.2f} months
Average Monthly Charges: ${average_monthly_charge:.2f}
Average Total Charges: ${average_total_charge:.2f}

Highest Churn Contract:
{highest_contract['Contract']} =
{highest_contract['ChurnRate']:.2f}%

Highest Churn Internet Service:
{highest_internet['InternetService']} =
{highest_internet['ChurnRate']:.2f}%
"""

                prompt = f"""
You are the strategic business advisor for NexaPulse AI.

Answer the user's exact question using ONLY the supplied
business data.

USER QUESTION:
{business_question}

BUSINESS DATA:
{context}

RULES:
1. Do not invent statistics.
2. Do not change the supplied values.
3. Do not claim unavailable data exists.
4. Give practical business recommendations.
5. Focus specifically on the user's question.
6. Mention the relevant KPI.
7. Explain why the recommendation matters.

Return the response using:

Recommendation:
Why This Matters:
Recommended Actions:
KPI to Monitor:
Priority:
Risk:
"""

                with st.spinner(
                    "Gemini is analyzing your business data..."
                ):

                    response = client.models.generate_content(
                        model="gemini-3.6-flash",
                        contents=prompt
                    )

                st.markdown(
                    """
                    <div class="recommendation-card">
                    """,
                    unsafe_allow_html=True
                )

                st.markdown(
                    response.text
                )

                st.markdown(
                    "</div>",
                    unsafe_allow_html=True
                )

        except Exception as e:

            st.error(
                f"Gemini recommendation failed: {e}"
            )


st.markdown(
    "</div>",
    unsafe_allow_html=True
)



# ============================================================
# METHODOLOGY
# ============================================================

with st.expander(
    "Feature 6 — Methodology"
):

    st.markdown(
        """
        ### AI Business Recommendation Pipeline

        **1. Database Analysis**

        Customer information is loaded directly from the
        existing `backend/nexapulse.db`.

        **2. KPI Calculation**

        NexaPulse AI calculates:

        - Total Customers
        - Active Customers
        - Churned Customers
        - Churn Rate
        - Average Tenure
        - Average Monthly Charges
        - Average Total Charges

        **3. Risk Detection**

        Customer groups are compared by:

        - Contract
        - Internet Service
        - Tenure
        - Customer charges

        **4. Recommendation Engine**

        Business rules identify areas requiring attention.

        **5. Generative AI**

        Gemini can interpret the real KPI values and produce
        focused strategic recommendations.

        **6. Decision Support**

        Management receives:

        - Recommended Actions
        - Priority
        - Risk
        - KPIs to Monitor
        - Strategic Insights
        """
    )
# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        NexaPulse AI • AI Business Recommendations •
        Customer Decision Intelligence • v1.0
    </div>
    """,
    unsafe_allow_html=True
)