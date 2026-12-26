

import sys
import json
from pathlib import Path

import streamlit as st


# ============================================================
# PROJECT ROOT
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ============================================================
# BACKEND IMPORT
# ============================================================

from backend.analytics.schema_analyzer import analyze_database
from backend.services.dashboard_modifier import (
    modify_dashboard_plan
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="NexaPulse AI | Dashboard Modifier",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# SESSION STATE
# ============================================================

if "dashboard_plan" not in st.session_state:
    st.session_state["dashboard_plan"] = None

if "last_modification" not in st.session_state:
    st.session_state["last_modification"] = ""


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    html,
    body,
    [class*="css"] {
        font-family: "Aptos", "Calibri", sans-serif;
    }

    .stApp {
        background:
            radial-gradient(
                circle at top right,
                rgba(20,184,166,0.08),
                transparent 35%
            ),
            #07111f;

        color: #f8fafc;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }

    /* ========================================================
       HEADER
       ======================================================== */

    .main-title {
        font-size: 36px;
        font-weight: 800;
        letter-spacing: -1px;
        color: #ffffff;
        margin-bottom: 5px;
    }
    .main-title span {
          background: linear-gradient(90deg, #20A4F3, #4F46E5, #7C3AED);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    }

    .subtitle {
        color: #94a3b8;
        font-size: 15px;
        margin-bottom: 28px;
    }

    .section-title {
        font-size: 22px;
        font-weight: 750;
        color: #ffffff;
        margin-top: 30px;
        margin-bottom: 15px;
    }

    /* ========================================================
       COMMAND CARD
       ======================================================== */

    .command-card {
        background:
            linear-gradient(
                145deg,
                rgba(15,30,48,0.98),
                rgba(7,20,34,0.98)
            );

        border: 1px solid rgba(20,184,166,0.20);
        border-radius: 18px;

        padding: 25px;

        box-shadow:
            0 15px 35px rgba(0,0,0,0.20);

        margin-top: 20px;
        margin-bottom: 20px;
    }

    .command-title {
        font-size: 18px;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 8px;
    }

    .command-description {
        color: #94a3b8;
        font-size: 13px;
        line-height: 1.6;
    }

    /* ========================================================
       PLAN CARD
       ======================================================== */

    .plan-card {
        background:
            linear-gradient(
                145deg,
                rgba(13,28,45,0.95),
                rgba(7,18,32,0.95)
            );

        border: 1px solid rgba(148,163,184,0.13);

        border-radius: 16px;

        padding: 20px;

        margin-bottom: 15px;
    }

    .plan-title {
        color: #ffffff;
        font-size: 16px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .plan-text {
        color: #94a3b8;
        font-size: 12px;
        line-height: 1.6;
    }

    /* ========================================================
       CHART ITEM
       ======================================================== */

    .chart-item {
        background:
            rgba(15,30,48,0.75);

        border:
            1px solid rgba(148,163,184,0.10);

        border-radius: 12px;

        padding: 15px;

        margin-bottom: 10px;
    }

    .chart-name {
        color: #5eead4;
        font-size: 14px;
        font-weight: 700;
    }

    .chart-type {
        color: #64748b;
        font-size: 11px;
        margin-top: 4px;
    }

    /* ========================================================
       STATUS
       ======================================================== */

    .status-card {
        background:
            rgba(20,184,166,0.06);

        border:
            1px solid rgba(20,184,166,0.16);

        border-radius: 12px;

        padding: 13px 16px;

        color: #94a3b8;

        font-size: 12px;

        margin-top: 18px;
    }

    .status-value {
        color: #5eead4;
        font-weight: 700;
    }

    </style>
    """,
    unsafe_allow_html=True
)



# ============================================================
# PAGE HEADER
# ============================================================

st.markdown(
    """
    <div class="main-title">
        AI <span>Dashboard</span> Modifier
    </div>

    <div class="subtitle">
        Modify your existing AI-generated dashboard using
        natural-language commands.
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# LOAD DATABASE SCHEMA
# ============================================================

try:

    schema = analyze_database()

except Exception as error:

    st.error(
        f"Unable to analyze database:\n{error}"
    )

    st.stop()


# ============================================================
# CHECK DASHBOARD
# ============================================================

current_plan = st.session_state.get(
    "dashboard_plan"
)


if not current_plan:

    st.markdown(
        """
        <div class="command-card">

        <div class="command-title">
                No Dashboard Available
        </div>

        <div class="command-description">
                Generate a dashboard first from the
                AI Dashboard Generator page.
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        "Open AI Dashboard Generator",
        type="primary"
    ):

        st.switch_page(
            "pages/11_AI_Dashboard_Generator.py"
        )

    st.stop()


# ============================================================
# CURRENT DASHBOARD
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Current Dashboard
    </div>
    """,
    unsafe_allow_html=True
)


dashboard_title = current_plan.get(
    "dashboard_title",
    "NexaPulse AI Dashboard"
)

dashboard_description = current_plan.get(
    "description",
    ""
)


st.markdown(
    f"""
    <div class="plan-card">

    <div class="plan-title">
            {dashboard_title}
    </div>

    <div class="plan-text">
            {dashboard_description}
    </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# CURRENT CHARTS
# ============================================================

charts = current_plan.get(
    "charts",
    []
)


if charts:

    st.markdown(
        """
        <div class="section-title">
            Current Charts
        </div>
        """,
        unsafe_allow_html=True
    )

    for index, chart in enumerate(charts):

        title = chart.get(
            "title",
            f"Chart {index + 1}"
        )

        chart_type = chart.get(
            "type",
            "bar"
        )

        table = chart.get(
            "table",
            ""
        )

        x_column = chart.get(
            "x_column",
            ""
        )

        y_column = chart.get(
            "y_column",
            ""
        )

        st.markdown(
            f"""
            <div class="chart-item">

            <div class="chart-name">
                    {index + 1}. {title}
            </div>

            <div class="chart-type">
                    Type: {chart_type}
                    &nbsp; | &nbsp;
                    Table: {table}
                    &nbsp; | &nbsp;
                    X: {x_column}
                    &nbsp; | &nbsp;
                    Y: {y_column}
            </div>

            </div>
            """,
            unsafe_allow_html=True
        )

else:

    st.info(
        "The current dashboard does not contain any charts."
    )


# ============================================================
# AI MODIFICATION COMMAND
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Modify Dashboard
    </div>

    <div class="command-card">

    <div class="command-title">
            AI Command
    </div>

    <div class="command-description">
            Tell NexaPulse AI exactly what you want to
            add, remove, replace, change, or show.
    </div>
    </div>
    """,
    unsafe_allow_html=True
)


modification_command = st.text_area(
    "Modification Command",
    placeholder=(
        "Examples:\n"
        "• Add churn analysis by payment method\n"
        "• Remove the contract chart\n"
        "• Replace the payment chart with internet service analysis\n"
        "• Add customer tenure versus monthly charges\n"
        "• Show customer distribution by gender\n"
        "• Remove all charts except churn analysis\n"
        "• Change the churn chart to a pie chart"
    ),
    height=150,
    key="feature2_modifier_command",
    label_visibility="collapsed"
)


# ============================================================
# ACTION BUTTONS
# ============================================================

col1, col2 = st.columns(
    [3, 1],
    gap="medium"
)


with col1:

    modify_button = st.button(
        "Apply AI Modification",
        type="primary",
        use_container_width=True
    )


with col2:

    reset_button = st.button(
        "Reset",
        use_container_width=True
    )


# ============================================================
# RESET MODIFICATION
# ============================================================

if reset_button:

    st.session_state["last_modification"] = ""

    if "feature2_modifier_command" in st.session_state:
        del st.session_state[
            "feature2_modifier_command"
        ]

    st.rerun()


# ============================================================
# APPLY AI MODIFICATION
# ============================================================

if modify_button:

    command = modification_command.strip()

    if not command:

        st.warning(
            "Please enter a modification command."
        )

    else:

        try:

            with st.spinner(
                "Gemini is modifying your dashboard..."
            ):

                updated_plan = modify_dashboard_plan(
                    current_plan=current_plan,
                    modification_command=command,
                    schema=schema
                )

            # ------------------------------------------------
            # SAVE UPDATED PLAN
            # ------------------------------------------------

            st.session_state[
                "dashboard_plan"
            ] = updated_plan

            st.session_state[
                "last_modification"
            ] = command

            st.success(
                "Dashboard modified successfully."
            )

            st.rerun()

        except Exception as error:

            st.error(
                "Dashboard modification failed:\n"
                f"{error}"
            )


# ============================================================
# LAST MODIFICATION
# ============================================================

last_modification = st.session_state.get(
    "last_modification",
    ""
)


if last_modification:

    st.markdown(
        f"""
        <div class="status-card">

            Last AI modification:

        <span class="status-value">
                {last_modification}
        </span>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# UPDATED PLAN PREVIEW
# ============================================================

updated_plan = st.session_state.get(
    "dashboard_plan"
)


if updated_plan:

    st.markdown(
        """
        <div class="section-title">
            Updated Dashboard Plan
        </div>
        """,
        unsafe_allow_html=True
    )

    updated_charts = updated_plan.get(
        "charts",
        []
    )

    if updated_charts:

        for index, chart in enumerate(
            updated_charts
        ):

            title = chart.get(
                "title",
                f"Chart {index + 1}"
            )

            chart_type = chart.get(
                "type",
                "bar"
            )

            description = chart.get(
                "description",
                ""
            )

            st.markdown(
                f"""
                <div class="chart-item">

                <div class="chart-name">
                        {index + 1}. {title}
                </div>

                <div class="chart-type">
                        {chart_type.upper()}
                        &nbsp; — &nbsp;
                        {description}
                </div>

                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        st.info(
            "No charts are currently configured."
        )


# ============================================================
# DEBUG / PLAN
# ============================================================

with st.expander(
    "View Current AI Dashboard Plan"
):

    st.json(
        st.session_state.get(
            "dashboard_plan",
            {}
        )
    )