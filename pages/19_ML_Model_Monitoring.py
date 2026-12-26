import streamlit as st
import requests
from pathlib import Path
import streamlit.components.v1 as components


st.set_page_config(
    page_title="NexaPulse AI | ML Monitoring",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CONFIG
# ------//--------------------------------------------

API_URL = "http://127.0.0.1:8000"

BASE_DIR = Path(__file__).resolve().parent.parent

REPORT_PATH = (
    BASE_DIR /
    "reports" /
    "monitoring" /
    "nexapulse_ml_monitoring.html"
)


# --------------------------------------------------
# CSS
# --------------------------------------------------

st.markdown(
    """
    <style>

    .stApp {
        background:
            radial-gradient(
                circle at 10% 10%,
                rgba(0, 166, 166, 0.12),
                transparent 30%
            ),
            radial-gradient(
                circle at 90% 90%,
                rgba(31, 78, 121, 0.18),
                transparent 35%
            ),
            #080b12;
        color: #ffffff;
    }

    .main-title {
        font-size: 34px;
        font-weight: 700;
        margin-bottom: 4px;
    }
    .main-title span {
        background:linear-gradient(90deg,#00bec8,#4d7cff,#8b6cff);
            -webkit-background-clip:text;
            -webkit-text-fill-color:transparent;
    }

    .subtitle {
        color: #9ca3af;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .metric-card {
        background: rgba(17, 24, 39, 0.85);
        border: 1px solid rgba(0, 166, 166, 0.30);
        border-radius: 16px;
        padding: 20px;
        min-height: 130px;
    }

    .metric-title {
        color: #9ca3af;
        font-size: 14px;
    }

    .metric-value {
        font-size: 30px;
        font-weight: 700;
        margin-top: 10px;
    }

    .status-good {
        color: #22c55e;
    }

    .status-warning {
        color: #f59e0b;
    }

    .info-card {
        background: rgba(17, 24, 39, 0.75);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 22px;
        margin-top: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">ML<span> Model </span> Monitoring</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
    Monitor customer data quality and detect data drift
    in NexaPulse AI machine-learning pipelines.
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# API STATUS
# --------------------------------------------------

try:

    response = requests.get(
        f"{API_URL}/monitoring/health",
        timeout=5
    )

    api_online = response.status_code == 200

except Exception:

    api_online = False


if api_online:

    api_status = "ONLINE"

else:

    api_status = "OFFLINE"


# --------------------------------------------------
# TOP METRICS
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.markdown(
        f"""
        <div class="metric-card">
        <div class="metric-title">Monitoring API</div>
        <div class="metric-value">
                {api_status}
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


with col2:

    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-title">Monitoring Engine</div>
            <div class="metric-value">
                Evidently
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


with col3:

    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-title">Data Source</div>
            <div class="metric-value">
                SQLite
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


with col4:

    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-title">Monitoring Type</div>
            <div class="metric-value">
                Data Drift
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# RUN MONITORING
# --------------------------------------------------

st.markdown("### Run Monitoring")

if st.button(
    "Run ML Monitoring",
    use_container_width=True
):

    if not api_online:

        st.error(
            "FastAPI is offline. Start the backend first."
        )

    else:

        with st.spinner(
            "Analyzing customer data..."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/monitoring/run",
                    timeout=120
                )

                if response.status_code == 200:

                    result = response.json()

                    st.session_state[
                        "monitoring_result"
                    ] = result

                    st.success(
                        "Monitoring completed successfully."
                    )

                else:

                    st.error(
                        response.text
                    )

            except Exception as e:

                st.error(
                    f"Monitoring failed: {e}"
                )


# --------------------------------------------------
# RESULTS
# --------------------------------------------------

result = st.session_state.get(
    "monitoring_result"
)


if result:

    st.markdown("### Monitoring Results")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Reference Rows",
            result.get(
                "reference_rows",
                0
            )
        )

    with c2:

        st.metric(
            "Current Rows",
            result.get(
                "current_rows",
                0
            )
        )

    with c3:

        st.metric(
            "Columns Checked",
            result.get(
                "columns_checked",
                0
            )
        )


# --------------------------------------------------
# REPORT
# --------------------------------------------------

if REPORT_PATH.exists():

    st.markdown(
        "### Evidently Monitoring Report"
    )

    with open(
        REPORT_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        html = file.read()

    components.html(
        html,
        height=850,
        scrolling=True
    )

    st.download_button(
        label="Download Monitoring Report",
        data=html,
        file_name="nexapulse_ml_monitoring.html",
        mime="text/html",
        use_container_width=True
    )

else:

    st.markdown(
        """
        <div class="info-card">
            <h4>No monitoring report yet</h4>
            <p>
            Click <b>Run ML Monitoring</b> to generate
            the Evidently report.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# HOW IT WORKS
# --------------------------------------------------

st.markdown("### Monitoring Pipeline")

st.markdown(
    """
    <div class="info-card">

    <b>1. Load customer data</b><br>
    NexaPulse reads customer records from SQLite.

    <br><br>

    <b>2. Prepare data</b><br>
    Numeric and categorical features are prepared
    for monitoring.

    <br><br>

    <b>3. Create reference/current datasets</b><br>
    The reference dataset represents the baseline,
    while current data represents incoming data.

    <br><br>

    <b>4. Detect data drift</b><br>
    Evidently compares the distributions of the
    reference and current datasets.

    <br><br>

    <b>5. Generate monitoring report</b><br>
    The results are stored as an HTML report.

    </div>
    """,
    unsafe_allow_html=True
)