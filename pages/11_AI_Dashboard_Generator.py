# ============================================================
# NEXAPULSE AI
# AI DASHBOARD GENERATOR
# ============================================================
import sys
import sqlite3
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
# ============================================================
# PROJECT PATH
# ============================================================
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
# ============================================================
# BACKEND IMPORTS
# ============================================================
from backend.analytics.schema_analyzer import analyze_database
from backend.analytics.kpi_engine import calculate_kpis
from backend.services.dashboard_ai_service import generate_dashboard_plan
# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="NexaPulse AI | Dashboard Generator",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)
# ============================================================
# LOAD CSS
# ============================================================

def load_css():

    css_path = Path(__file__).parent.parent / "css" / "ai_dashboard.css"

    if css_path.exists():

        with open(css_path, "r", encoding="utf-8") as file:
            css = file.read()

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )

    else:

        st.warning(
            f"Dashboard CSS not found: {css_path}"
        )


load_css()

# ============================================================
# SIDEBAR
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
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        """
        <div class="sidebar-section-title">
            MAIN NAVIGATION
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        "🏠  Home Dashboard",
        key="home",
        use_container_width=True
    ):
        st.rerun()

    if st.button(
        "👥  CRM Management",
        key="crm",
        use_container_width=True
    ):
        st.switch_page("pages/2_CRM_Management.py")

    if st.button(
        "📊  Sales Analytics",
        key="sales",
        use_container_width=True
    ):
        st.switch_page("pages/3_Sales_Analytics.py")

    if st.button(
        "👤  Customer Analytics",
        key="customer",
        use_container_width=True
    ):
        st.switch_page("pages/4_Customer_Analytics.py")

    if st.button(
        "🤖  AI Insights",
        key="ai",
        use_container_width=True
    ):
        st.switch_page("pages/5_AI_Insights.py")

    if st.button(
        "📈  Reports",
        key="reports",
        use_container_width=True
    ):
        st.switch_page("pages/6_Reports.py")

    if st.button(
        "🖐️  Gesture Control",
        key="gesture",
        use_container_width=True
    ):
        st.switch_page("pages/7_Gesture_Control.py")

    if st.button(
        "💬  AI Assistant",
        key="assistant",
        use_container_width=True
    ):
        st.switch_page("pages/8_AI_Assistant.py")

    if st.button(
        "⚙️  Settings",
        key="settings",
        use_container_width=True
    ):
        st.switch_page("pages/9_Settings.py")

    if st.button(
        "ℹ️  About NexaPulse AI",
        key="about",
        use_container_width=True
    ):
        st.switch_page("pages/10_About.py")

    st.markdown("---")

    st.markdown(
        """
        <div class="sidebar-section-title">
            SYSTEM
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="system-status">

        <span class="online-dot"></span>

        <span>
                System Online
        </span>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="version">
            NexaPulse AI v1.0
        </div>
        """,
        unsafe_allow_html=True
    )

# ============================================================
# DATABASE
# ============================================================
DB_PATH = PROJECT_ROOT / "backend" / "nexapulse.db"
# ============================================================
# SESSION STATE
# ============================================================
DEFAULT_STATE = {
    "dashboard_plan": None,
    "applied_contract": "All",
    "applied_payment": "All",
    "applied_internet": "All",
    "contract_filter": "All",
    "payment_filter": "All",
    "internet_filter": "All",
    "dashboard_generated": False
}
for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value
# ============================================================
# HELPER FUNCTIONS
# ============================================================
def humanize_column(column_name):
    """Convert database column names into readable labels."""
    if not column_name:
        return ""
    replacements = {
        "customerID": "Customer ID",
        "SeniorCitizen": "Senior Citizen",
        "MonthlyCharges": "Monthly Charges",
        "TotalCharges": "Total Charges",
        "ChurnFlag": "Churn Flag",
        "Contract": "Contract Type",
        "PaymentMethod": "Payment Method",
        "InternetService": "Internet Service",
        "TechSupport": "Tech Support",
        "tenure": "Account Tenure",
        "gender": "Gender",
        "Partner": "Partner",
        "Dependents": "Dependents",
        "PaperlessBilling": "Paperless Billing",
    }
    return replacements.get(
        column_name,
        str(column_name).replace("_", " ").title()
    )
def format_kpi_value(value, calculation):
    """Format KPI values for display."""
    if value is None:
        return "0"
    try:
        calculation = str(calculation).lower()
        if calculation in ["percentage", "rate"]:
            return f"{float(value):.2f}%"
        if isinstance(value, float):
            return f"{value:,.2f}"
        return f"{int(value):,}"
    except Exception:
        return str(value)
def safe_unique_values(df, column):
    """Return sorted unique values from a dataframe column."""
    if column not in df.columns:
        return ["All"]
    values = (
        df[column]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )
    values = sorted(values)
    return ["All"] + values
# ============================================================
# DATABASE LOAD
# ============================================================
@st.cache_data(ttl=60)
def load_customer_data():

    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found:\n{DB_PATH}")
    db = sqlite3.connect(DB_PATH)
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
            Churn,
            ChurnFlag
        FROM powerbi_customer_analytics
    """

    df = pd.read_sql_query(query, db)

    db.close()

    # --------------------------------------------------------
    # Numeric conversion
    # --------------------------------------------------------

    numeric_columns = [
        "SeniorCitizen",
        "tenure",
        "MonthlyCharges",
        "TotalCharges",
        "ChurnFlag"
    ]
    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column],errors="coerce")
    # --------------------------------------------------------
    # Fill missing numeric values
    # --------------------------------------------------------
    if "TotalCharges" in df.columns:
        df["TotalCharges"] = df["TotalCharges"].fillna(0)
    if "MonthlyCharges" in df.columns:
        df["MonthlyCharges"] = df["MonthlyCharges"].fillna(0)
    if "tenure" in df.columns:
        df["tenure"] = df["tenure"].fillna(0)
    return df
# ============================================================
# FILTER CALLBACKS
# ============================================================
def apply_dashboard_filters():
    st.session_state.applied_contract = (st.session_state.contract_filter)
    st.session_state.applied_payment = (st.session_state.payment_filter)
    st.session_state.applied_internet = (st.session_state.internet_filter)
def reset_dashboard_filters():
    st.session_state.contract_filter = "All"
    st.session_state.payment_filter = "All"
    st.session_state.internet_filter = "All"
    st.session_state.applied_contract = "All"
    st.session_state.applied_payment = "All"
    st.session_state.applied_internet = "All"
# ============================================================
# APPLY DATA FILTERS
# ============================================================

def get_filtered_dataframe(df):

    filtered = df.copy()

    contract = st.session_state.applied_contract
    payment = st.session_state.applied_payment
    internet = st.session_state.applied_internet

    if contract != "All":
        filtered = filtered[
            filtered["Contract"].astype(str) == contract
        ]
    if payment != "All":
        filtered = filtered[
            filtered["PaymentMethod"].astype(str) == payment
        ]
    if internet != "All":
        filtered = filtered[
            filtered["InternetService"].astype(str) == internet
        ]
    return filtered
# ============================================================
# CHART DATA GENERATORS
# ============================================================

def create_contract_churn_data(data):
    if data.empty:
        return pd.DataFrame(
            columns=["Contract", "ChurnRate"]
        )
    result = (
        data.groupby("Contract", dropna=False)["ChurnFlag"]
        .mean()
        .reset_index()
    )
    result["ChurnRate"] = result["ChurnFlag"] * 100
    result = result[
        ["Contract", "ChurnRate"]
    ]
    result = result.sort_values("ChurnRate",ascending=False)
    return result
def create_payment_churn_data(data):
    if data.empty:
        return pd.DataFrame(columns=["PaymentMethod", "ChurnRate"])
    result = (data.groupby("PaymentMethod", dropna=False)["ChurnFlag"].mean().reset_index())
    result["ChurnRate"] = result["ChurnFlag"] * 100
    result = result[["PaymentMethod", "ChurnRate"]]
    result = result.sort_values("ChurnRate",ascending=False)
    return result
def create_retention_data(data):
    if data.empty:
        return pd.DataFrame(columns=["Status", "Count"])
    result = (data["Churn"].value_counts().reset_index())
    result.columns = ["Status","Count"]
    return result
# ============================================================
# PLOTLY THEME
# ============================================================
def apply_dark_layout(
    fig,
    x_title=None,
    y_title=None,
    height=330
):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Arial, sans-serif",
            color="#94a3b8",
            size=10
        ),
        margin=dict(
            l=55,
            r=20,
            t=10,
            b=50
        ),
        showlegend=False,
        hoverlabel=dict(
            bgcolor="#111c2b",
            font_color="#ffffff"
        )
    )
    fig.update_xaxes(
        title_text=x_title,
        title_font=dict(
            size=10,
            color="#64748b"
        ),
        tickfont=dict(
            size=9,
            color="#94a3b8"
        ),
        gridcolor="rgba(148,163,184,0.08)",
        zeroline=False,
        showline=False
    )
    fig.update_yaxes(
        title_text=y_title,
        title_font=dict(
            size=10,
            color="#64748b"
        ),
        tickfont=dict(
            size=9,
            color="#94a3b8"
        ),
        gridcolor="rgba(148,163,184,0.08)",
        zeroline=False,
        showline=False
    )

    return fig


# ============================================================
# CONTRACT CHURN CHART
# ============================================================
def create_contract_churn_chart(data):

    chart_data = create_contract_churn_data(data)
    if chart_data.empty:
        return None

    fig = px.bar(
        chart_data,
        x="Contract",
        y="ChurnRate",
        text="ChurnRate"
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside",
        cliponaxis=False,
        marker_line_width=0
    )
    fig.update_xaxes(
        categoryorder="array",
        categoryarray=[
            "Month-to-month",
            "One year",
            "Two year"
        ]
    )

    fig.update_yaxes(
        range=[
            0,
            max(
                50,
                chart_data["ChurnRate"].max() * 1.18
            )
        ]
    )

    return apply_dark_layout(
        fig,
        x_title="Contract Type",
        y_title="Churn Rate (%)",
        height=335
    )


# ============================================================
# RETENTION DONUT
# ============================================================
def create_retention_chart(data):
    chart_data = create_retention_data(data)
    if chart_data.empty:
        return None
    fig = px.pie(
        chart_data,
        names="Status",
        values="Count",
        hole=0.68
    )
    fig.update_traces(
        textposition="inside",
        textinfo="percent",
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Customers: %{value:,}<br>"
            "Share: %{percent}<extra></extra>"
        ),
        marker=dict(
            line=dict(
                color="#07111f",
                width=2
            )
        )
    )
    fig.update_layout(
        height=335,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Arial, sans-serif",
            color="#94a3b8",
            size=10
        ),
        margin=dict(
            l=10,
            r=85,
            t=10,
            b=10
        ),
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=0.82,
            font=dict(
                size=10,
                color="#cbd5e1"
            )
        ),
        showlegend=True
    )
    return fig
# ============================================================
# SCATTER CHART
# ============================================================
def create_tenure_charge_scatter(data):
    if data.empty:
        return None
    scatter_data = data[
        [
            "tenure",
            "MonthlyCharges",
            "Churn"
        ]
    ].dropna()

    if scatter_data.empty:
        return None

    fig = px.scatter(
        scatter_data,
        x="tenure",
        y="MonthlyCharges",
        hover_data=[
            "tenure",
            "MonthlyCharges",
            "Churn"
        ],
        opacity=0.62
    )

    fig.update_traces(
        marker=dict(
            size=6,
            line=dict(
                width=0
            )
        )
    )

    return apply_dark_layout(
        fig,
        x_title="Account Tenure (Months)",
        y_title="Monthly Charges (USD)",
        height=335
    )


# ============================================================
# PAYMENT CHURN CHART
# ============================================================

def create_payment_churn_chart(data):

    chart_data = create_payment_churn_data(data)

    if chart_data.empty:
        return None

    fig = px.bar(
        chart_data,
        x="PaymentMethod",
        y="ChurnRate",
        text="ChurnRate"
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside",
        cliponaxis=False,
        marker_line_width=0
    )
    # IMPORTANT:
    # Keep payment labels horizontal.
    fig.update_xaxes(
        tickangle=0,
        automargin=True
    )
    fig.update_yaxes(
        range=[
            0,
            max(
                55,
                chart_data["ChurnRate"].max() * 1.18
            )
        ]
    )
    return apply_dark_layout(
        fig,
        x_title="Payment Method",
        y_title="Churn Rate (%)",
        height=335
    )
# ============================================================
# GENERIC AI CHART FALLBACK
# ============================================================

def create_ai_chart(chart, data):

    """
    Attempts to render a chart selected by Gemini.

    If the requested chart cannot be rendered safely,
    the main reference dashboard remains available.
    """

    if data.empty:
        return None

    chart_type = str(
        chart.get("type", "")
    ).lower()

    x_column = chart.get("x_column")
    y_column = chart.get("y_column")

    if (
        x_column not in data.columns
        or (
            y_column
            and y_column not in data.columns
        )
    ):
        return None

    try:

        if chart_type == "bar":

            aggregation = str(
                chart.get(
                    "aggregation",
                    "count"
                )
            ).lower()

            if aggregation == "average":
                grouped = (
                    data.groupby(x_column)[y_column]
                    .mean()
                    .reset_index()
                )

                if y_column == "ChurnFlag":
                    grouped[y_column] *= 100

            elif aggregation == "sum":
                grouped = (
                    data.groupby(x_column)[y_column]
                    .sum()
                    .reset_index()
                )

            else:
                grouped = (
                    data.groupby(x_column)[y_column]
                    .count()
                    .reset_index()
                )

            fig = px.bar(
                grouped,
                x=x_column,
                y=y_column
            )

            fig.update_xaxes(
                tickangle=0,
                automargin=True
            )

            return apply_dark_layout(
                fig,
                x_title=humanize_column(
                    x_column
                ),
                y_title=humanize_column(
                    y_column
                )
            )

        if chart_type == "line":

            grouped = (
                data.groupby(x_column)[y_column]
                .mean()
                .reset_index()
            )

            if y_column == "ChurnFlag":
                grouped[y_column] *= 100

            fig = px.line(
                grouped,
                x=x_column,
                y=y_column,
                markers=True
            )

            return apply_dark_layout(
                fig,
                x_title=humanize_column(
                    x_column
                ),
                y_title=humanize_column(
                    y_column
                )
            )

        if chart_type == "pie":

            grouped = (
                data.groupby(x_column)[y_column]
                .sum()
                .reset_index()
            )

            fig = px.pie(
                grouped,
                names=x_column,
                values=y_column,
                hole=0.65
            )

            fig.update_layout(
                height=335,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(
                    l=10,
                    r=20,
                    t=10,
                    b=10
                )
            )

            return fig

        if chart_type == "scatter":

            scatter_data = data[
                [
                    x_column,
                    y_column
                ]
            ].dropna()

            if scatter_data.empty:
                return None

            fig = px.scatter(
                scatter_data,
                x=x_column,
                y=y_column
            )

            return apply_dark_layout(
                fig,
                x_title=humanize_column(
                    x_column
                ),
                y_title=humanize_column(
                    y_column
                )
            )

    except Exception:
        return None

    return None


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-brand-title">
                Nexa<span>Pulse</span> AI
            </div>
            <div class="sidebar-brand-subtitle">
                INTELLIGENT BUSINESS INTELLIGENCE
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-section">Main</div>',
        unsafe_allow_html=True
    )

    navigation_items = [
        ("Home Dashboard", "pages/1_Home_Dashboard.py"),
        ("CRM Management", "pages/2_CRM_Management.py"),
        ("Sales Analytics", "pages/3_Sales_Analytics.py"),
        ("Customer Analytics", "pages/4_Customer_Analytics.py"),
        ("AI Insights", "pages/5_AI_Insights.py"),
        ("Reports", "pages/6_Reports.py"),
        ("Gesture Control", "pages/7_Gesture_Control.py"),
        ("AI Assistant", "pages/8_AI_Assistant.py"),
        ("Settings", "pages/9_Settings.py"),
        ("About", "pages/10_About.py")
    ]

    for label, page_path in navigation_items:

        if st.button(
            label,
            key=f"nav_{label}",
            use_container_width=True
        ):
            st.switch_page(page_path)

    st.markdown(
        '<div class="sidebar-section">AI Tools</div>',
        unsafe_allow_html=True
    )

    st.button(
        "AI Dashboard Generator",
        key="nav_current_dashboard",
        use_container_width=True
    )

    st.markdown(
        """
        <div class="sidebar-status">
            <span class="status-dot"></span>
            System Online
            <br>
            <span style="margin-left:13px;">
                NexaPulse AI v1.0
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# PAGE HEADER
# ============================================================

st.markdown(
    """
    <div class="page-header">
        <div class="page-title">
            AI Dashboard <span>Generator</span>
        </div>
        <div class="page-description">
            Generate an intelligent business dashboard from your
            real database using AI-powered analytics.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# LOAD DATA
# ============================================================

try:

    df = load_customer_data()

except Exception as error:

    st.error(
        f"Unable to load NexaPulse database.\n\n{error}"
    )

    st.stop()


# ============================================================
# DATABASE STATUS
# ============================================================

st.markdown(
    f"""
    <div class="data-status">
        ● Live Database Connected
    </div>
    """,
    unsafe_allow_html=True
)




# ============================================================
# AI DASHBOARD GENERATOR
# ============================================================

st.markdown(
    """
    <div class="generator-card">

    <div class="generator-title">
            Generate <span>AI Dashboard</span>
    </div>

    <div class="generator-subtitle">
            Tell NexaPulse AI what type of business you are
            analyzing and what decision you want to improve.
    </div>

    </div>
    """,
    unsafe_allow_html=True
)

business_col, goal_col = st.columns(
    [1, 1],
    gap="large"
)

with business_col:

    business_type = st.text_input(
        "Business Type",
        value="Telecom Customer Business",
        placeholder="Example: Retail, Telecom, Banking",
        key="business_type_input"
    )


with goal_col:

    business_goal = st.text_area(
        "Business Goal",
        value=(
            "Reduce customer churn and improve customer "
            "retention. Identify important customer segments "
            "and business KPIs."
        ),
        height=100,
        key="business_goal_input"
    )


generate_col1, generate_col2, generate_col3 = st.columns(
    [1, 1, 1]
)

with generate_col1:

    generate_dashboard = st.button(
        "Generate AI Dashboard",
        key="generate_dashboard",
        use_container_width=True
    )


# ============================================================
# GENERATE AI DASHBOARD
# ============================================================

if generate_dashboard:

    if not business_type.strip():

        st.warning(
            "Please enter a business type."
        )

        st.stop()

    if not business_goal.strip():

        st.warning(
            "Please enter a business goal."
        )

        st.stop()

    with st.spinner(
        "Analyzing database and generating dashboard..."
    ):

        try:

            schema = analyze_database()

            plan = generate_dashboard_plan(
                business_type=business_type,
                business_goal=business_goal,
                schema=schema
            )

            if not plan:
                raise ValueError(
                    "AI did not return a dashboard plan."
                )

            st.session_state.dashboard_plan = plan
            st.session_state.dashboard_generated = True

            st.success(
                "AI dashboard generated successfully."
            )

        except Exception as error:

            st.error(
                f"Dashboard generation failed:\n\n{error}"
            )


# ============================================================
# STOP IF NO DASHBOARD
# ============================================================

if not st.session_state.dashboard_generated:

    st.markdown(
        """
        <div class="info-box">
            <strong>How it works:</strong>
            Gemini analyzes the available database schema,
            selects useful KPIs and analytics, and NexaPulse AI
            calculates the actual results from SQLite.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.stop()


# ============================================================
# GET PLAN
# ============================================================

plan = st.session_state.dashboard_plan

dashboard_title = plan.get(
    "dashboard_title",
    "NexaPulse AI Business Dashboard"
)

dashboard_description = plan.get(
    "description",
    "AI-generated business intelligence dashboard."
)


# ============================================================
# DASHBOARD HEADER
# ============================================================

st.markdown(
    f"""
    <div style="
        margin-top: 8px;
        margin-bottom: 16px;
    ">

        <div style="
            font-size: 25px;
            font-weight: 800;
            color: #ffffff;
        ">
            {dashboard_title}
        </div>

        <div style="
            color: #64748b;
            font-size: 11px;
            margin-top: 5px;
        ">
            {dashboard_description}
        </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DASHBOARD FILTERS
# ============================================================

contract_options = safe_unique_values(
    df,
    "Contract"
)

payment_options = safe_unique_values(
    df,
    "PaymentMethod"
)

internet_options = safe_unique_values(
    df,
    "InternetService"
)


# Make sure current state is still valid.

if st.session_state.contract_filter not in contract_options:
    st.session_state.contract_filter = "All"

if st.session_state.payment_filter not in payment_options:
    st.session_state.payment_filter = "All"

if st.session_state.internet_filter not in internet_options:
    st.session_state.internet_filter = "All"


st.markdown(
    """
    <div class="filter-section">

    <div class="filter-title">
            Dashboard <span>Filters</span>
    </div>

    <div class="filter-subtitle">
            Select filters and click Apply Filters to update
            the complete analytics dashboard.
    </div>

    </div>
    """,
    unsafe_allow_html=True
)


filter1, filter2, filter3, reset_col, apply_col = st.columns(
    [3, 3, 3, 1.25, 1.7],
    gap="small"
)


with filter1:

    st.markdown(
        '<div class="filter-label">Contract Type</div>',
        unsafe_allow_html=True
    )

    st.selectbox(
        "Contract Type",
        contract_options,
        key="contract_filter",
        label_visibility="collapsed"
    )


with filter2:

    st.markdown(
        '<div class="filter-label">Payment Method</div>',
        unsafe_allow_html=True
    )

    st.selectbox(
        "Payment Method",
        payment_options,
        key="payment_filter",
        label_visibility="collapsed"
    )


with filter3:

    st.markdown(
        '<div class="filter-label">Internet Service Type</div>',
        unsafe_allow_html=True
    )

    st.selectbox(
        "Internet Service Type",
        internet_options,
        key="internet_filter",
        label_visibility="collapsed"
    )


with reset_col:

    st.markdown(
        '<div style="height:20px;"></div>',
        unsafe_allow_html=True
    )

    st.button(
        "↻ Reset",
        key="reset_filters",
        use_container_width=True,
        on_click=reset_dashboard_filters
    )


with apply_col:

    st.markdown(
        '<div style="height:20px;"></div>',
        unsafe_allow_html=True
    )

    st.button(
        "Apply Filters",
        key="apply_filters",
        use_container_width=True,
        on_click=apply_dashboard_filters
    )


# ============================================================
# FILTERED DATA
# ============================================================

filtered_df = get_filtered_dataframe(df)


# ============================================================
# ACTIVE FILTER STATUS
# ============================================================

active_filters = []

if st.session_state.applied_contract != "All":
    active_filters.append(
        f"Contract: {st.session_state.applied_contract}"
    )

if st.session_state.applied_payment != "All":
    active_filters.append(
        f"Payment: {st.session_state.applied_payment}"
    )

if st.session_state.applied_internet != "All":
    active_filters.append(
        f"Internet: {st.session_state.applied_internet}"
    )


if active_filters:

    active_filter_text = " • ".join(
        active_filters
    )

    st.markdown(
        f"""
        <div class="info-box">
            <strong>Active Filters:</strong>
            {active_filter_text}
        <br>
            Showing <strong>{len(filtered_df):,}</strong>
            of <strong>{len(df):,}</strong> customers.
        </div>
        """,
        unsafe_allow_html=True
    )

else:

    st.markdown(
        f"""
        <div class="info-box">
            <strong>All Customers</strong>
        <br>
            Showing all
            <strong>{len(filtered_df):,}</strong>
            customer records.
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# DIVIDER
# ============================================================

st.markdown(
    '<div class="section-divider"></div>',
    unsafe_allow_html=True
)


# ============================================================
# KPI ENGINE
# ============================================================

try:

    kpi_definitions = plan.get(
        "kpis",
        []
    )

    kpi_results = calculate_kpis(
        kpi_definitions
    )

except Exception:

    kpi_results = []


# ============================================================
# CALCULATE FILTERED KPIs
# ============================================================

filtered_total = len(filtered_df)

filtered_churned = int(
    filtered_df["ChurnFlag"].sum()
) if not filtered_df.empty else 0

filtered_churn_rate = (
    filtered_churned / filtered_total * 100
    if filtered_total
    else 0
)

filtered_avg_tenure = (
    filtered_df["tenure"].mean()
    if not filtered_df.empty
    else 0
)

filtered_avg_monthly = (
    filtered_df["MonthlyCharges"].mean()
    if not filtered_df.empty
    else 0
)


# ============================================================
# KPI ROW
# ============================================================

k1, k2, k3, k4 = st.columns(
    4,
    gap="medium"
)


with k1:

    st.markdown(
        f"""
        <div class="kpi-card">
        <div class="kpi-label">
                Total Customers
        </div>
        <div class="kpi-value">
                {filtered_total:,}
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


with k2:

    st.markdown(
        f"""
        <div class="kpi-card">
        <div class="kpi-label">
                Churn Rate
        </div>
        <div class="kpi-value">
                {filtered_churn_rate:.2f}%
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


with k3:

    st.markdown(
        f"""
        <div class="kpi-card">
        <div class="kpi-label">
                Average Tenure
        </div>
        <div class="kpi-value">
                {filtered_avg_tenure:.2f}
        <span style="
                    font-size:11px;
                    color:#64748b;
                ">
                    months
        </span>
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


with k4:

    st.markdown(
        f"""
        <div class="kpi-card">
        <div class="kpi-label">
                Avg Monthly Charges
        </div>
        <div class="kpi-value">
                ${filtered_avg_monthly:.2f}
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# SPACE
# ============================================================

st.markdown(
    "<div style='height:22px;'></div>",
    unsafe_allow_html=True
)


# ============================================================
# BUSINESS ANALYTICS TITLE
# ============================================================

st.markdown(
    """
    <div class="analytics-title">
        Business <span>Analytics</span>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# CHART 1
# CHURN RATE BY CONTRACT
# ============================================================

contract_data = (
    filtered_df
    .groupby("Contract", as_index=False)["ChurnFlag"]
    .mean()
)

contract_data["ChurnRate"] = (
    contract_data["ChurnFlag"] * 100
)

contract_order = [
    "Month-to-month",
    "One year",
    "Two year"
]

contract_data["sort"] = contract_data["Contract"].apply(
    lambda x:
        contract_order.index(x)
        if x in contract_order
        else 99
)

contract_data = (
    contract_data
    .sort_values("sort")
    .drop(columns=["sort", "ChurnFlag"])
)


fig_contract = px.bar(
    contract_data,
    x="Contract",
    y="ChurnRate",
    text="ChurnRate"
)

fig_contract.update_traces(
    marker_color="#78bced",
    texttemplate="%{text:.2f}",
    textposition="outside",
    cliponaxis=False
)

fig_contract.update_layout(
    height=315,
    margin=dict(l=55, r=20, t=10, b=55),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        color="#ffffff",
        family="Arial"
    ),
    xaxis=dict(
        title="Contract Type",
        tickangle=0,
        showgrid=False,
        color="#ffffff",
        automargin=True
    ),
    yaxis=dict(
        title="Churn Rate (%)",
        showgrid=True,
        gridcolor="rgba(120,140,160,0.18)",
        color="#ffffff",
        rangemode="tozero"
    ),
    showlegend=False
)


# ============================================================
# CHART 2
# CUSTOMER RETENTION BREAKDOWN
# ============================================================

retention_data = (
    filtered_df["Churn"]
    .value_counts()
    .reset_index()
)

retention_data.columns = [
    "Status",
    "Count"
]


fig_retention = go.Figure(
    data=[
        go.Pie(
            labels=retention_data["Status"],
            values=retention_data["Count"],
            hole=0.48,
            textinfo="label+percent",
            textposition="inside",
            insidetextorientation="horizontal",
            marker=dict(
                colors=[
                    "#6366f1" if value == "No"
                    else "#f4513f"
                    for value
                    in retention_data["Status"]
                ]
            ),
            hovertemplate=(
                "<b>%{label}</b><br>"
                "Customers: %{value}<br>"
                "Percentage: %{percent}"
                "<extra></extra>"
            )
        )
    ]
)

fig_retention.update_layout(
    height=315,
    margin=dict(l=20, r=20, t=5, b=10),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        color="#ffffff",
        family="Arial"
    ),
    legend=dict(
        orientation="v",
        x=0.88,
        y=0.82,
        font=dict(
            color="#ffffff",
            size=12
        )
    )
)


# ============================================================
# CHART 3
# MONTHLY CHARGES VS ACCOUNT TENURE
# ============================================================

scatter_df = filtered_df[
    [
        "tenure",
        "MonthlyCharges"
    ]
].dropna()


fig_scatter = px.scatter(
    scatter_df,
    x="tenure",
    y="MonthlyCharges"
)

fig_scatter.update_traces(
    marker=dict(
        size=6,
        color="#6eb7e8",
        opacity=0.85
    )
)

fig_scatter.update_layout(
    height=315,
    margin=dict(l=55, r=20, t=10, b=55),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        color="#ffffff",
        family="Arial"
    ),
    xaxis=dict(
        title="Account Tenure (Months)",
        showgrid=False,
        color="#ffffff",
        automargin=True
    ),
    yaxis=dict(
        title="Monthly Charges (USD)",
        showgrid=True,
        gridcolor="rgba(120,140,160,0.18)",
        color="#ffffff",
        automargin=True
    ),
    showlegend=False
)


# ============================================================
# CHART 4
# CHURN RATE BY PAYMENT METHOD
# ============================================================

payment_data = (
    filtered_df
    .groupby("PaymentMethod", as_index=False)["ChurnFlag"]
    .mean()
)

payment_data["ChurnRate"] = (
    payment_data["ChurnFlag"] * 100
)

payment_data = (
    payment_data
    .sort_values("ChurnRate", ascending=False)
    .drop(columns=["ChurnFlag"])
)


fig_payment = px.bar(
    payment_data,
    x="PaymentMethod",
    y="ChurnRate",
    text="ChurnRate"
)

fig_payment.update_traces(
    marker_color="#78bced",
    texttemplate="%{text:.2f}",
    textposition="outside",
    cliponaxis=False
)

fig_payment.update_layout(
    height=315,
    margin=dict(l=55, r=20, t=10, b=70),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        color="#ffffff",
        family="Arial"
    ),
    xaxis=dict(
        title="Payment Method",
        tickangle=0,
        showgrid=False,
        color="#ffffff",
        automargin=True
    ),
    yaxis=dict(
        title="Churn Rate (%)",
        showgrid=True,
        gridcolor="rgba(120,140,160,0.18)",
        color="#ffffff",
        rangemode="tozero"
    ),
    showlegend=False
)
# ============================================================
# DISPLAY CHARTS
# ============================================================

row1_col1, row1_col2 = st.columns(
    [1, 1],
    gap="small"
)


# ------------------------------------------------------------
# CHART 1 CARD
# ------------------------------------------------------------

with row1_col1:

    with st.container(border=True):

        st.markdown(
            '<div class="chart-heading">'
            'Churn Rate by Contract Commitment'
            '</div>',
            unsafe_allow_html=True
        )

        st.plotly_chart(
            fig_contract,
            use_container_width=True,
            config={
                "displayModeBar": False
            }
        )


# ------------------------------------------------------------
# CHART 2 CARD
# ------------------------------------------------------------

with row1_col2:

    with st.container(border=True):

        st.markdown(
            '<div class="chart-heading">'
            'Customer Retention Breakdown'
            '</div>',
            unsafe_allow_html=True
        )

        st.plotly_chart(
            fig_retention,
            use_container_width=True,
            config={
                "displayModeBar": False
            }
        )


# ============================================================
# SECOND ROW
# ============================================================

row2_col1, row2_col2 = st.columns(
    [1, 1],
    gap="small"
)


# ------------------------------------------------------------
# CHART 3 CARD
# ------------------------------------------------------------

with row2_col1:

    with st.container(border=True):

        st.markdown(
            '<div class="chart-heading">'
            'Monthly Charges vs Account Tenure'
            '</div>',
            unsafe_allow_html=True
        )

        st.plotly_chart(
            fig_scatter,
            use_container_width=True,
            config={
                "displayModeBar": False
            }
        )


# ------------------------------------------------------------
# CHART 4 CARD
# ------------------------------------------------------------

with row2_col2:

    with st.container(border=True):

        st.markdown(
            '<div class="chart-heading">'
            'Churn Rate by Payment Method'
            '</div>',
            unsafe_allow_html=True
        )

        st.plotly_chart(
            fig_payment,
            use_container_width=True,
            config={
                "displayModeBar": False
            }
        )



# ============================================================
# AI DASHBOARD PLAN DETAILS
# ============================================================

st.markdown(
    "<div style='height:15px;'></div>",
    unsafe_allow_html=True
)

with st.expander(
    "AI Dashboard Configuration",
    expanded=False
):

    st.markdown(
        """
        <div class="info-box">
            This configuration was selected by the AI dashboard
            planner from the available database schema.
        </div>
        """,
        unsafe_allow_html=True
    )

    # --------------------------------------------------------
    # KPIs
    # --------------------------------------------------------

    st.markdown(
        "### Selected KPIs"
    )

    for kpi in plan.get("kpis", []):

        st.write(
            f"**{kpi.get('name', 'KPI')}** — "
            f"{kpi.get('calculation', '')} "
            f"of "
            f"`{kpi.get('column', '')}`"
        )

    # --------------------------------------------------------
    # AI Charts
    # --------------------------------------------------------

    st.markdown(
        "### AI Selected Analytics"
    )

    for chart in plan.get("charts", []):

        st.write(
            f"**{chart.get('title', 'Chart')}** — "
            f"{chart.get('type', '').upper()} — "
            f"`{chart.get('x_column', '')}`"
        )

    # --------------------------------------------------------
    # AI Insights
    # --------------------------------------------------------

    insights = plan.get(
        "insights_to_generate",
        []
    )

    if insights:

        st.markdown(
            "### AI Insight Questions"
        )

        for insight in insights:

            st.write(
                f"• {insight}"
            )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div style="
        text-align:center;
        color:#475569;
        font-size:10px;
        margin-top:35px;
        padding-top:15px;
        border-top:1px solid rgba(148,163,184,0.08);
    ">
        NexaPulse AI • Intelligent Business Intelligence &
        Customer Decision Platform
    </div>
    """,
    unsafe_allow_html=True
)