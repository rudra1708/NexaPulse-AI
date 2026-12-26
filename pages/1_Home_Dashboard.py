import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from pathlib import Path

from utils.api_client import (
    get_customer_kpis,
    get_sales_analytics,
)

from utils.auth import (
    initialize_session,
    is_authenticated,
    render_user_profile,
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NexaPulse AI | Home Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# SESSION INITIALIZATION
# ============================================================

initialize_session()


# ============================================================
# AUTHENTICATION CHECK
# ============================================================

if not is_authenticated():
    st.switch_page("app.py")
    st.stop()


# ============================================================
# LOAD CSS
# ============================================================

def load_css():
    """
    Load the Home Dashboard CSS file.
    """

    css_path = (
        Path(__file__).resolve().parent.parent
        / "css"
        / "home_dashboard.css"
    )

    if css_path.exists():

        try:
            with open(
                css_path,
                "r",
                encoding="utf-8"
            ) as file:

                st.markdown(
                    f"<style>{file.read()}</style>",
                    unsafe_allow_html=True,
                )

        except Exception as e:

            st.warning(
                f"Unable to load dashboard CSS: {e}"
            )

    else:

        st.warning(
            f"Dashboard CSS not found: {css_path}"
        )


load_css()


# ============================================================
# USER PROFILE
# ============================================================

# IMPORTANT:
# render_user_profile() already contains `with st.sidebar:`
# Therefore DO NOT call it inside another sidebar block.

render_user_profile()


# ============================================================
# FALLBACK KPI DATA
# ============================================================

fallback_kpis = {
    "total_customers": 7043,
    "senior_citizens": 1142,
    "senior_citizen_percentage": 16.21,
    "churned_customers": 1869,
    "churn_rate": 26.54,
}


# ============================================================
# LOAD KPI DATA
# ============================================================

try:

    kpis = get_customer_kpis()

    if not isinstance(kpis, dict):
        kpis = fallback_kpis.copy()

except Exception:

    kpis = fallback_kpis.copy()

    st.warning(
        "Unable to load live KPI data. "
        "Fallback values are being displayed."
    )


# ============================================================
# SAFE KPI VALUES
# ============================================================

try:
    total_customers = int(
        kpis.get("total_customers", 0)
    )
except (TypeError, ValueError):
    total_customers = 0


try:
    churned_customers = int(
        kpis.get("churned_customers", 0)
    )
except (TypeError, ValueError):
    churned_customers = 0


try:
    churn_rate = float(
        kpis.get("churn_rate", 0)
    )
except (TypeError, ValueError):
    churn_rate = 0.0


try:
    senior_citizens = int(
        kpis.get("senior_citizens", 0)
    )
except (TypeError, ValueError):
    senior_citizens = 0


try:
    senior_citizen_percentage = float(
        kpis.get(
            "senior_citizen_percentage",
            0
        )
    )
except (TypeError, ValueError):
    senior_citizen_percentage = 0.0


# ============================================================
# LOAD SALES DATA
# ============================================================

try:

    sales_data = get_sales_analytics()

    if not isinstance(sales_data, list):
        sales_data = []

except Exception:

    sales_data = []

    st.warning(
        "Unable to load live sales analytics. "
        "Fallback revenue data will be displayed."
    )


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="sidebar-brand">

        <div class="sidebar-logo">
                ⚡
        </div>

        <div>

        <div class="sidebar-brand-name">
                    NEXA<span>PULSE</span>
        </div>

        <div class="sidebar-brand-subtitle">
                    AI BUSINESS INTELLIGENCE
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    st.markdown(
        """
        <div class="sidebar-section-title">
            MAIN NAVIGATION
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # HOME
    # --------------------------------------------------------

    if st.button(
        "🏠  Home Dashboard",
        key="nav_home_dashboard",
        use_container_width=True,
    ):
        st.rerun()

    # --------------------------------------------------------
    # CRM
    # --------------------------------------------------------

    if st.button(
        "👥  CRM Management",
        key="nav_crm_management",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/2_CRM_Management.py"
        )

    # --------------------------------------------------------
    # SALES
    # --------------------------------------------------------

    if st.button(
        "📊  Sales Analytics",
        key="nav_sales_analytics",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/3_Sales_Analytics.py"
        )

    # --------------------------------------------------------
    # CUSTOMER ANALYTICS
    # --------------------------------------------------------

    if st.button(
        "👤  Customer Analytics",
        key="nav_customer_analytics",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/4_Customer_Analytics.py"
        )

    # --------------------------------------------------------
    # SALES FORECASTING
    # --------------------------------------------------------

    if st.button(
        "📈  Sales Forecasting",
        key="nav_sales_forecasting",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/13_Sales_Forecasting.py"
        )

    # --------------------------------------------------------
    # CUSTOMER SEGMENTATION
    # --------------------------------------------------------

    if st.button(
        "🎯  Customer Segmentation",
        key="nav_customer_segmentation",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/14_Customer_Segmentation.py"
        )

    # --------------------------------------------------------
    # SENTIMENT ANALYSIS
    # --------------------------------------------------------

    if st.button(
        "💬  Sentiment Analysis",
        key="nav_sentiment_analysis",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/15_Sentiment_Analysis.py"
        )

    # --------------------------------------------------------
    # AI RECOMMENDATIONS
    # --------------------------------------------------------

    if st.button(
        "🧠  AI Recommendations",
        key="nav_ai_recommendations",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/16_AI_Business_Recommendations.py"
        )

    # --------------------------------------------------------
    # AI DECISION SIMULATOR
    # --------------------------------------------------------

    if st.button(
        "⚡  AI Decision Simulator",
        key="nav_ai_decision_simulator",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/17_AI_Decision_Simulator.py"
        )

    # --------------------------------------------------------
    # DASHBOARD MODIFIER
    # --------------------------------------------------------

    if st.button(
        "🛠️  Dashboard Modifier",
        key="nav_dashboard_modifier",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/18_Dashboard_Modifier.py"
        )

    # --------------------------------------------------------
    # ML MONITORING
    # --------------------------------------------------------

    if st.button(
        "📡  ML Model Monitoring",
        key="nav_ml_model_monitoring",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/19_ML_Model_Monitoring.py"
        )

    # --------------------------------------------------------
    # VOICE INSIGHTS
    # --------------------------------------------------------

    if st.button(
        "🔊  Voice Insights",
        key="nav_voice_insights",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/20_Voice_Insights.py"
        )

    st.markdown("---")

    # --------------------------------------------------------
    # AI DASHBOARD GENERATOR
    # --------------------------------------------------------

    if st.button(
        "🤖  AI Dashboard Generator",
        key="nav_ai_dashboard_generator",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/11_AI_Dashboard_Generator.py"
        )

    # --------------------------------------------------------
    # SETTINGS
    # --------------------------------------------------------

    if st.button(
        "⚙️  Settings",
        key="nav_settings",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/9_Settings.py"
        )

    # --------------------------------------------------------
    # ABOUT
    # --------------------------------------------------------

    if st.button(
        "ℹ️  About NexaPulse AI",
        key="nav_about",
        use_container_width=True,
    ):
        st.switch_page(
            "pages/10_About.py"
        )

    st.markdown("---")

    # --------------------------------------------------------
    # SYSTEM STATUS
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="sidebar-section-title">
            SYSTEM
        </div>

        <div class="system-status">
            <span class="online-dot"></span>
            <span>System Online</span>
        </div>

        <div class="version">
            NexaPulse AI v1.0
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# PAGE HEADER
# ============================================================

st.markdown(
    """
    <div class="page-header">

    <div class="page-title">
            Executive <span>Overview</span>
    </div>

    <div class="page-subtitle">
            Real-time business insights and analytics dashboard.
    </div>

    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# KPI CARDS
# ============================================================

col1, col2, col3, col4 = st.columns(4)


# ============================================================
# KPI 1 — TOTAL CUSTOMERS
# ============================================================

with col1:

    st.markdown(
        f"""
        <div class="kpi-card">

        <div class="kpi-icon">
                👥
        </div>

        <div class="kpi-title">
                TOTAL CUSTOMERS
        </div>

        <div class="kpi-value">
                {total_customers:,}
        </div>

        <div class="kpi-change">
                Live data from FastAPI
        </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# KPI 2 — CHURNED CUSTOMERS
# ============================================================

with col2:

    st.markdown(
        f"""
        <div class="kpi-card">

        <div class="kpi-icon">
                💰
        </div>

        <div class="kpi-title">
                CHURNED CUSTOMERS
        </div>

        <div class="kpi-value">
                {churned_customers:,}
        </div>

        <div class="kpi-change">
                Live customer analytics
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# KPI 3 — CHURN RATE
# ============================================================

with col3:

    st.markdown(
        f"""
        <div class="kpi-card">

        <div class="kpi-icon">
                📉
        </div>

        <div class="kpi-title">
                CHURN RATE
        </div>

        <div class="kpi-value">
                {churn_rate:.2f}%
        </div>

        <div class="kpi-change">
                Calculated from customer data
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# KPI 4 — SENIOR CITIZENS
# ============================================================

with col4:

    st.markdown(
        f"""
        <div class="kpi-card">

        <div class="kpi-icon">
                👤
        </div>

        <div class="kpi-title">
                SENIOR CITIZENS
        </div>

        <div class="kpi-value">
                {senior_citizens:,}
        </div>

        <div class="kpi-change">
                {senior_citizen_percentage:.2f}% of customers
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# DASHBOARD GRID
# ============================================================

left, right = st.columns([1.6, 1])


# ============================================================
# SALES PERFORMANCE
# ============================================================

with left:

    st.markdown(
        """
        <div class="dashboard-card">

        <div class="card-header">

        <div>

        <div class="card-title">
                        Sales Performance
        </div>

        <div class="card-subtitle">
                        Monthly revenue overview
        </div>

        </div>

        <div class="card-badge">   LIVE
        </div>

        </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # Convert API response into DataFrame
    # --------------------------------------------------------

    live_revenue = pd.DataFrame(
        sales_data
    )

    revenue_data = pd.DataFrame()


    # --------------------------------------------------------
    # Validate sales data
    # --------------------------------------------------------

    if (
        not live_revenue.empty
        and "date" in live_revenue.columns
        and "revenue" in live_revenue.columns
    ):

        live_revenue["date"] = pd.to_datetime(
            live_revenue["date"],
            errors="coerce",
        )

        live_revenue["revenue"] = pd.to_numeric(
            live_revenue["revenue"],
            errors="coerce",
        )

        live_revenue = live_revenue.dropna(
            subset=["date"]
        )

        live_revenue["revenue"] = (
            live_revenue["revenue"]
            .fillna(0)
        )


        # ----------------------------------------------------
        # Monthly aggregation
        # ----------------------------------------------------

        if not live_revenue.empty:

            live_revenue["month"] = (
                live_revenue["date"]
                .dt.to_period("M")
            )

            monthly = (
                live_revenue
                .groupby(
                    "month",
                    as_index=False
                )["revenue"]
                .sum()
            )

            monthly["Month"] = (
                monthly["month"]
                .dt.strftime("%b %Y")
            )

            monthly["Revenue"] = (
                monthly["revenue"] / 1_000_000
            )

            revenue_data = monthly[
                ["Month", "Revenue"]
            ].copy()


    # ========================================================
    # FALLBACK REVENUE DATA
    # ========================================================

    if revenue_data.empty:

        revenue_data = pd.DataFrame(
            {
                "Month": [
                    "Jan",
                    "Feb",
                    "Mar",
                    "Apr",
                    "May",
                    "Jun",
                    "Jul",
                    "Aug",
                    "Sep",
                    "Oct",
                    "Nov",
                    "Dec",
                ],
                "Revenue": [
                    12.4,
                    14.2,
                    13.8,
                    16.5,
                    18.2,
                    17.6,
                    20.4,
                    22.1,
                    21.5,
                    24.3,
                    26.2,
                    28.4,
                ],
            }
        )

        revenue_data["data_source"] = "Fallback"

    else:

        revenue_data["data_source"] = "Live"


    # ========================================================
    # TREND FORECAST
    # ========================================================

    revenue_data["Trend Forecast"] = (
        revenue_data["Revenue"]
        .rolling(
            window=3,
            min_periods=1
        )
        .mean()
        .shift(1)
        .fillna(
            revenue_data["Revenue"]
        )
    )


    # ========================================================
    # PLOTLY CHART
    # ========================================================

    fig = go.Figure()


    # --------------------------------------------------------
    # Actual Revenue
    # --------------------------------------------------------

    fig.add_trace(
        go.Scatter(
            x=revenue_data["Month"],
            y=revenue_data["Revenue"],
            mode="lines+markers",
            name="Revenue",
            line=dict(
                color="#3b82f6",
                width=3,
            ),
            marker=dict(
                size=6
            ),
        )
    )


    # --------------------------------------------------------
    # Trend Forecast
    # --------------------------------------------------------

    fig.add_trace(
        go.Scatter(
            x=revenue_data["Month"],
            y=revenue_data["Trend Forecast"],
            mode="lines",
            name="Trend Forecast",
            line=dict(
                color="#8b5cf6",
                width=2,
                dash="dash",
            ),
        )
    )


    # ========================================================
    # CHART DESIGN
    # ========================================================

    fig.update_layout(
        height=330,

        margin=dict(
            l=10,
            r=10,
            t=10,
            b=10,
        ),

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(
            color="#dbe4f0"
        ),

        xaxis=dict(
            showgrid=False,
            zeroline=False,
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(120,140,170,0.12)",
            zeroline=False,
            tickprefix="₹",
            ticksuffix="M",
        ),

        legend=dict(
            orientation="h",
            y=1.08,
            x=0,
        ),

        hovermode="x unified",
    )


    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": False
        },
    )


# ============================================================
# AI BUSINESS INSIGHTS
# ============================================================

with right:

    st.markdown(
        """
        <div class="dashboard-card">
        <div class="card-title">
                AI Business Insights
            </div>

        <div class="card-subtitle">
                Generated intelligence
        </div>
        <div class="insight">
        <span class="insight-icon">
                    ⚡
        </span>
        <div>

        <b>
                        Sales opportunity detected
        </b>

        <p>
                        Customer activity should be monitored
                        for emerging sales opportunities.
        </p>
        </div>
        </div>
        <div class="insight">

        <span class="insight-icon">
                    🎯
        </span>
        <div>
        <b>
                        Retention opportunity
        </b>
        <p>
                        High-risk customers can be prioritized
                        for retention analysis.
        </p>
        </div>
        </div>
        <div class="insight">
        <span class="insight-icon">
                    📊
        </span>
        <div>
        <b>
                        Forecast updated
        </b>
        <p>
                        Revenue trend estimate has been
                        refreshed from available sales data.
        </p>
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# MODULES
# ============================================================

st.markdown(
    """
    <div class="section-heading">
        NexaPulse AI Modules
   </div>
    """,
    unsafe_allow_html=True,
)
m1, m2, m3, m4 = st.columns(4)
modules = [
    (
        "👥",
        "CRM Analytics",
        "Customer relationship intelligence",
    ),

    (
        "📊",
        "Sales Intelligence",
        "Revenue and sales analytics",
    ),

    (
        "🤖",
        "ML Predictions",
        "Predictive business models",
    ),

    (
        "🧠",
        "AI Insights",
        "Generative AI recommendations",
    ),
]


for column, module in zip(
    [m1, m2, m3, m4],
    modules
):

    with column:

        st.markdown(
            f"""
            <div class="module-card">
            <div class="module-icon">{module[0]}</div>
            <div class="module-title">{module[1]}</div>
            <div class="module-description">{module[2]}
            </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div style="
        text-align:center;
        margin-top:35px;
        padding:15px 0;
        color:#71869b;
        font-size:11px;
    ">
        NexaPulse AI • Intelligent Business Intelligence &
        Customer Decision Platform • v1.0
    </div>
    """,
    unsafe_allow_html=True,
)