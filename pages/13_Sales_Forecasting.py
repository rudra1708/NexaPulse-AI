import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
import sqlite3
import warnings
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
warnings.filterwarnings("ignore")
# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="NexaPulse AI | Sales Forecasting",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)
# ============================================================
# DATABASE
# ============================================================
DB_PATH = PROJECT_ROOT / "backend" / "nexapulse.db"
# ============================================================
# LOAD CSS
# ============================================================
def load_css():
    css_path = Path(__file__).parent.parent / "css" / "sales_forecasting.css"
    if css_path.exists():
        with open(css_path, "r", encoding="utf-8") as file:
            css = file.read()
        st.markdown(f"<style>{css}</style>",unsafe_allow_html=True)
    else:
        st.warning(f"Dashboard CSS not found: {css_path}")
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
        <div class="sidebar-brand-name">NEXA<span>PULSE</span></div>
        <div class="sidebar-brand-subtitle">AI BUSINESS INTELLIGENCE</div>
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("---")
    st.markdown(
        """
        <div class="sidebar-section-title">MAIN NAVIGATION</div>
        """,
        unsafe_allow_html=True
    )
    navigation = [
        ("🏠  Home Dashboard", "pages/1_Home_Dashboard.py"),
        ("👥  CRM Management", "pages/2_CRM_Management.py"),
        ("📊  Sales Analytics", "pages/3_Sales_Analytics.py"),
        ("👤  Customer Analytics", "pages/4_Customer_Analytics.py"),
        ("🤖  AI Insights", "pages/5_AI_Insights.py"),
        ("📈  Reports", "pages/6_Reports.py"),
        ("🖐️  Gesture Control", "pages/7_Gesture_Control.py"),
        ("💬  AI Assistant", "pages/8_AI_Assistant.py"),
        ("⚙️  Settings", "pages/9_Settings.py"),
        ("ℹ️  About NexaPulse AI", "pages/10_About.py"),
    ]
    for label, page in navigation:
        if st.button(label,use_container_width=True,key=label):
            try:
                st.switch_page(page)
            except Exception:
                st.warning(
                    f"Page not found: {page}"
                )


    st.markdown("---")

    st.markdown(
        """
        <div style="
            color:#667085;
            font-size:10px;
            letter-spacing:1px;
            text-align:center;
        ">
            SALES FORECASTING
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def humanize_column(column):

    if not column:
        return "Value"

    text = str(column)

    text = text.replace("_", " ")
    text = text.replace("-", " ")

    result = ""

    for index, char in enumerate(text):

        if (
            index > 0
            and char.isupper()
            and text[index - 1].islower()
        ):
            result += " "

        result += char

    return result.strip().title()


# ============================================================
# DATABASE TABLES
# ============================================================

def get_tables():

    if not DB_PATH.exists():
        return []

    db = sqlite3.connect(DB_PATH)

    try:

        tables = pd.read_sql_query(
            """
            SELECT name
            FROM sqlite_master
            WHERE type='table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
            """,
            db
        )

        return tables["name"].tolist()
    except Exception:
        return []
    finally:
        db.close()
def get_columns(table):
    db = sqlite3.connect(DB_PATH)
    try:
        result = db.execute(
            f'PRAGMA table_info("{table}")'
        ).fetchall()

        return [
            row[1]
            for row in result
        ]

    except Exception:

        return []

    finally:

        db.close()

def load_table(table):
    db = sqlite3.connect(DB_PATH)
    try:
        return pd.read_sql_query(
            f'SELECT * FROM "{table}"',
            db
        )

    except Exception:

        return pd.DataFrame()

    finally:

        db.close()


# ============================================================
# FIND DATE COLUMN
# ============================================================

def detect_date_column(df):

    candidates = [

        "date",
        "Date",
        "order_date",
        "OrderDate",
        "orderDate",
        "sales_date",
        "SalesDate",
        "transaction_date",
        "TransactionDate",
        "created_at",
        "createdAt",
        "timestamp",
        "month",
        "Month",
        "year",
        "Year"

    ]

    for column in candidates:

        if column in df.columns:

            converted = pd.to_datetime(
                df[column],
                errors="coerce"
            )

            if converted.notna().sum() > 0:

                return column


    # Try automatic detection

    for column in df.columns:

        if (
            df[column].dtype == "object"
            or "date" in column.lower()
            or "time" in column.lower()
        ):

            converted = pd.to_datetime(
                df[column],
                errors="coerce"
            )

            if converted.notna().sum() >= max(
                3,
                int(len(df) * 0.5)
            ):

                return column


    return None


# ============================================================
# FIND SALES COLUMN
# ============================================================

def detect_sales_column(df):

    candidates = [

        "sales",
        "Sales",
        "revenue",
        "Revenue",
        "amount",
        "Amount",
        "total_sales",
        "TotalSales",
        "total_amount",
        "TotalAmount",
        "sales_amount",
        "SalesAmount",
        "price",
        "Price",
        "total",
        "Total",
        "MonthlyCharges",
        "TotalCharges"

    ]


    for column in candidates:

        if column in df.columns:

            numeric = pd.to_numeric(
                df[column],
                errors="coerce"
            )

            if numeric.notna().sum() > 0:

                return column


    # Automatic numeric detection

    numeric_columns = []

    for column in df.columns:

        numeric = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        if numeric.notna().sum() > 0:

            numeric_columns.append(
                (
                    column,
                    numeric.notna().sum()
                )
            )


    if numeric_columns:

        # Prefer columns whose names indicate money/sales

        keywords = [
            "sale",
            "revenue",
            "amount",
            "price",
            "charge",
            "income",
            "profit"
        ]

        for column, count in numeric_columns:

            name = column.lower()

            if any(
                word in name
                for word in keywords
            ):

                return column


        return numeric_columns[0][0]


    return None


# ============================================================
# PREPARE SALES DATA
# ============================================================

def prepare_sales_data(
    df,
    date_column,
    sales_column,
    frequency
):

    data = df.copy()


    data["__date__"] = pd.to_datetime(
        data[date_column],
        errors="coerce"
    )


    data["__sales__"] = pd.to_numeric(
        data[sales_column],
        errors="coerce"
    )


    data = data.dropna(
        subset=[
            "__date__",
            "__sales__"
        ]
    )


    if data.empty:
        return pd.DataFrame()


    data = data.sort_values(
        "__date__"
    )


    if frequency == "Daily":

        grouped = (
            data
            .groupby(
                data["__date__"].dt.floor("D")
            )["__sales__"]
            .sum()
            .reset_index()
        )

    elif frequency == "Weekly":

        grouped = (
            data
            .groupby(
                data["__date__"].dt.to_period("W")
            )["__sales__"]
            .sum()
            .reset_index()
        )

        grouped["__date__"] = (
            grouped["__date__"]
            .dt.start_time
        )

    else:

        grouped = (
            data
            .groupby(
                data["__date__"].dt.to_period("M")
            )["__sales__"]
            .sum()
            .reset_index()
        )

        grouped["__date__"] = (
            grouped["__date__"]
            .dt.start_time
        )


    grouped = grouped.rename(
        columns={
            "__sales__": "sales"
        }
    )


    return grouped[
        [
            "__date__",
            "sales"
        ]
    ].rename(
        columns={
            "__date__": "date"
        }
    )


# ============================================================
# FORECAST MODEL
# ============================================================

def create_forecast(
    data,
    periods
):

    history = data.copy()

    history = history.sort_values(
        "date"
    ).reset_index(
        drop=True
    )


    if len(history) < 2:

        return pd.DataFrame()


    y = history["sales"].astype(float).values

    x = np.arange(
        len(y)
    )


    # --------------------------------------------------------
    # LINEAR TREND MODEL
    # --------------------------------------------------------

    try:

        coefficients = np.polyfit(
            x,
            y,
            1
        )

        slope = coefficients[0]
        intercept = coefficients[1]

        future_x = np.arange(
            len(y),
            len(y) + periods
        )

        predictions = (
            slope * future_x
            + intercept
        )

    except Exception:

        slope = 0

        predictions = np.repeat(
            y[-1],
            periods
        )


    # --------------------------------------------------------
    # PREVENT NEGATIVE SALES
    # --------------------------------------------------------

    predictions = np.maximum(
        predictions,
        0
    )


    # --------------------------------------------------------
    # DETERMINE FREQUENCY
    # --------------------------------------------------------

    if len(history) >= 3:

        median_gap = (
            history["date"]
            .diff()
            .dropna()
            .dt.days
            .median()
        )

    else:

        median_gap = 30


    if median_gap <= 1:

        offset = pd.Timedelta(
            days=1
        )

    elif median_gap <= 8:

        offset = pd.Timedelta(
            weeks=1
        )

    else:

        offset = pd.DateOffset(
            months=1
        )


    future_dates = []

    current_date = history[
        "date"
    ].iloc[-1]


    for _ in range(periods):

        current_date = (
            current_date + offset
        )

        future_dates.append(
            current_date
        )


    forecast = pd.DataFrame({

        "date": future_dates,

        "forecast": predictions

    })


    return forecast


# ============================================================
# PLOTLY THEME
# ============================================================

def apply_theme(fig):

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(
            family="Arial",
            size=13,
            color="#E8EDF3"
        ),

        margin=dict(
            l=65,
            r=30,
            t=65,
            b=80
        ),

        hoverlabel=dict(
            bgcolor="#151D28",
            bordercolor="#21C7C7",
            font=dict(
                color="#FFFFFF"
            )
        ),

        xaxis=dict(
            title_font=dict(
                size=14
            ),
            tickfont=dict(
                size=12
            ),
            tickangle=0,
            automargin=True,
            showgrid=False
        ),

        yaxis=dict(
            title_font=dict(
                size=14
            ),
            tickfont=dict(
                size=12
            ),
            automargin=True,
            gridcolor="rgba(255,255,255,0.10)"
        )
    )

    return fig


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <div class="main-title">
        NexaPulse <span>AI</span> Sales Forecasting
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
        Predict future sales using historical business data
        and AI-powered analytics.
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DATABASE CHECK
# ============================================================

if not DB_PATH.exists():

    st.error(
        f"Database not found: {DB_PATH}"
    )

    st.stop()


tables = get_tables()


if not tables:

    st.error(
        "No database tables were found."
    )

    st.stop()


# ============================================================
# CONFIGURATION
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Forecast <span>Configuration</span>
    </div>
    """,
    unsafe_allow_html=True
)


config_col1, config_col2, config_col3 = st.columns(
    [1.3, 1.3, 1]
)


with config_col1:

    selected_table = st.selectbox(
        "Sales Data Table",
        tables
    )


df = load_table(
    selected_table
)


if df.empty:

    st.warning(
        "Selected table contains no data."
    )

    st.stop()


detected_date = detect_date_column(
    df
)

detected_sales = detect_sales_column(
    df
)


columns = list(
    df.columns
)


with config_col2:

    if detected_date in columns:

        default_date_index = columns.index(
            detected_date
        )

    else:

        default_date_index = 0


    date_column = st.selectbox(
        "Date Column",
        columns,
        index=default_date_index
    )


with config_col3:

    if detected_sales in columns:

        default_sales_index = columns.index(
            detected_sales
        )

    else:

        default_sales_index = 0


    sales_column = st.selectbox(
        "Sales / Revenue Column",
        columns,
        index=default_sales_index
    )


config_col4, config_col5 = st.columns(
    [1, 1]
)


with config_col4:

    frequency = st.selectbox(
        "Forecast Frequency",
        [
            "Daily",
            "Weekly",
            "Monthly"
        ],
        index=2
    )


with config_col5:

    forecast_periods = st.slider(
        "Forecast Periods",
        min_value=3,
        max_value=24,
        value=6
    )


# ============================================================
# GENERATE FORECAST BUTTON
# ============================================================

generate_forecast = st.button(
    "Generate AI Sales Forecast",
    type="primary",
    use_container_width=True
)


# ============================================================
# FORECAST
# ============================================================

if generate_forecast:

    with st.spinner(
        "Preparing historical sales data..."
    ):

        sales_data = prepare_sales_data(
            df,
            date_column,
            sales_column,
            frequency
        )


    if sales_data.empty:

        st.error(
            "Unable to prepare sales data. "
            "Check the selected date and sales columns."
        )

        st.stop()


    if len(sales_data) < 2:

        st.error(
            "At least two valid time periods are required "
            "for forecasting."
        )

        st.stop()


    with st.spinner(
        "Generating sales forecast..."
    ):

        forecast_data = create_forecast(
            sales_data,
            forecast_periods
        )


    if forecast_data.empty:

        st.error(
            "Forecast generation failed."
        )

        st.stop()


    st.session_state[
        "sales_history"
    ] = sales_data

    st.session_state[
        "sales_forecast"
    ] = forecast_data

    st.session_state[
        "sales_frequency"
    ] = frequency

    st.session_state[
        "sales_table"
    ] = selected_table

    st.session_state[
        "sales_column"
    ] = sales_column


# ============================================================
# DISPLAY FORECAST
# ============================================================

if (
    "sales_history"
    not in st.session_state
):

    st.markdown(
        """
        <div class="forecast-box"
             style="margin-top:40px;text-align:center;">

        <div style="
                font-size:23px;
                font-weight:800;
                color:white;
            ">
                Ready to Forecast Future Sales
        </div>

        <div style="
                color:#8f9aaa;
                margin-top:10px;
                font-size:14px;
            ">
                Select your sales table, date column,
                revenue column and forecast period.
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.stop()


history = st.session_state[
    "sales_history"
]

forecast = st.session_state[
    "sales_forecast"
]


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_sales = history[
    "sales"
].sum()


average_sales = history[
    "sales"
].mean()


last_sales = history[
    "sales"
].iloc[-1]


forecast_total = forecast[
    "forecast"
].sum()


first_forecast = forecast[
    "forecast"
].iloc[0]


last_forecast = forecast[
    "forecast"
].iloc[-1]


if last_sales != 0:

    forecast_change = (
        (last_forecast - last_sales)
        / abs(last_sales)
    ) * 100

else:

    forecast_change = 0


# ============================================================
# KPI HEADER
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Executive <span>Forecast KPIs</span>
    </div>
    """,
    unsafe_allow_html=True
)


kpi_columns = st.columns(
    4
)


kpis = [

    (
        "Historical Sales",
        total_sales
    ),

    (
        "Average Period Sales",
        average_sales
    ),

    (
        "Next Period Forecast",
        first_forecast
    ),

    (
        "Forecast Change",
        forecast_change
    )

]


for index, (
    title,
    value
) in enumerate(kpis):

    with kpi_columns[index]:

        if title == "Forecast Change":

            display = f"{value:+.2f}%"

        else:

            display = f"{value:,.2f}"


        st.markdown(
            f"""
            <div class="metric-card">

            <div class="metric-title">
                    {title}
            </div>

            <div class="metric-value">
                    {display}
            </div>

            <div class="metric-line"></div>

            </div>
            """,
            unsafe_allow_html=True
        )


# ============================================================
# HISTORICAL SALES CHART
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Historical <span>Sales Trend</span>
    </div>
    """,
    unsafe_allow_html=True
)


fig_history = px.line(

    history,

    x="date",

    y="sales",

    markers=True,

    title="Historical Sales Performance"
)


fig_history.update_traces(
    line=dict(
        width=3
    ),
    marker=dict(
        size=7
    )
)


fig_history.update_xaxes(
    title_text="Date",
    tickangle=0,
    automargin=True
)


fig_history.update_yaxes(
    title_text="Sales / Revenue",
    automargin=True
)


fig_history = apply_theme(
    fig_history
)
st.markdown(
    """
    <div style="
        border: 1px solid rgba(33, 199, 199, 0.25);
        border-radius: 16px;
        padding: 18px 18px 8px 18px;
        background: linear-gradient(
            145deg,
            rgba(24,32,44,0.96),
            rgba(12,17,25,0.96)
        );
        box-shadow: 0 8px 25px rgba(0,0,0,0.20);
        margin-bottom: 25px;
    ">
        <div style="
            color:#21c7c7;
            font-size:16px;
            font-weight:700;
            margin-bottom:8px;
        ">
            Historical Sales Performance
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.plotly_chart(
    fig_history,
    use_container_width=True,
    key="historical_sales_chart"
)


# ============================================================
# FORECAST CHART
# ============================================================

st.markdown(
    """
    <div class="section-title">
        AI <span>Sales Forecast</span>
    </div>
    """,
    unsafe_allow_html=True
)


fig_forecast = go.Figure()


# Historical line

fig_forecast.add_trace(
    go.Scatter(
        x=history["date"],
        y=history["sales"],
        mode="lines+markers",
        name="Historical Sales",
        line=dict(
            width=3
        )
    )
)


# Forecast line

fig_forecast.add_trace(
    go.Scatter(
        x=forecast["date"],
        y=forecast["forecast"],
        mode="lines+markers",
        name="Forecast",
        line=dict(
            width=3,
            dash="dash"
        ),
        marker=dict(
            size=8
        )
    )
)


fig_forecast.update_layout(
    title="Historical vs Forecasted Sales",
    xaxis_title="Date",
    yaxis_title="Sales / Revenue"
)


fig_forecast = apply_theme(
    fig_forecast
)


st.plotly_chart(
    fig_forecast,
    use_container_width=True,
    key="forecast_chart"
)


# ============================================================
# FORECAST DETAILS
# ============================================================

left, right = st.columns(
    2
)


# ============================================================
# FORECAST SUMMARY
# ============================================================

with left:

    st.markdown(
        """
        <div class="section-title">
            Forecast <span>Summary</span>
        </div>
        """,
        unsafe_allow_html=True
    )


    if forecast_change > 5:

        trend = "Strong upward sales trend"

    elif forecast_change > 0:

        trend = "Moderate upward sales trend"

    elif forecast_change < -5:

        trend = "Significant downward sales trend"

    else:

        trend = "Relatively stable sales trend"


    st.markdown(
        f"""
        <div class="forecast-box">

        <div style="
                color:#8e9aaa;
                font-size:13px;
            ">
                Expected Trend
        </div>

        <div style="
                color:white;
                font-size:22px;
                font-weight:800;
                margin-top:7px;
            ">
                {trend}
        </div>

        <br>

        <div style="
                color:#8e9aaa;
                font-size:13px;
            ">
                Forecasted Revenue
        </div>

        <div style="
                color:#21c7c7;
                font-size:24px;
                font-weight:800;
                margin-top:5px;
            ">
                {forecast_total:,.2f}
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# FORECAST TABLE
# ============================================================

with right:

    st.markdown(
        """
        <div class="section-title">
            Forecast <span>Details</span>
        </div>
        """,
        unsafe_allow_html=True
    )


    display_forecast = forecast.copy()


    display_forecast[
        "date"
    ] = display_forecast[
        "date"
    ].dt.strftime(
        "%d %b %Y"
    )


    display_forecast[
        "forecast"
    ] = display_forecast[
        "forecast"
    ].round(2)


    display_forecast.columns = [
        "Date",
        "Forecast Sales"
    ]


    st.dataframe(
        display_forecast,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# AI BUSINESS INTERPRETATION
# ============================================================

st.markdown(
    """
    <div class="section-title">
        AI <span>Business Interpretation</span>
    </div>
    """,
    unsafe_allow_html=True
)


if forecast_change > 10:

    recommendation = (
        "The forecast indicates strong potential sales growth. "
        "Consider increasing inventory, marketing capacity and "
        "customer acquisition activities before the expected "
        "increase in demand."
    )

elif forecast_change > 0:

    recommendation = (
        "The forecast indicates moderate sales growth. "
        "Maintain current operations while monitoring demand "
        "and conversion performance."
    )

elif forecast_change < -10:

    recommendation = (
        "The forecast indicates a significant potential decline "
        "in sales. Review pricing, customer retention, marketing "
        "campaigns and product demand before the forecast period."
    )

else:

    recommendation = (
        "The forecast indicates relatively stable sales. "
        "Focus on customer retention, operational efficiency "
        "and incremental revenue opportunities."
    )


st.markdown(
    f"""
    <div class="info-box">

    <b style="color:#21c7c7;">
            NexaPulse AI Recommendation
    </b>

    <br><br>

        {recommendation}

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DATA INFORMATION
# ============================================================

with st.expander(
    "View Forecast Data"
):

    st.dataframe(
        history,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# MODEL INFORMATION
# ============================================================

with st.expander(
    "Forecasting Model Information"
):

    st.markdown(
        """
        ### Forecasting Pipeline

        **1. Data Collection**

        Sales data is loaded directly from the NexaPulse
        SQLite database.

        **2. Data Preprocessing**

        Date values are converted into time-series format
        and sales values are converted into numeric values.

        **3. Aggregation**

        Data is aggregated according to the selected
        Daily, Weekly or Monthly frequency.

        **4. Trend Analysis**

        Historical sales are used to identify the underlying
        sales trend.

        **5. Forecast Generation**

        A trend-based forecasting model generates future
        sales estimates.

        **6. Business Interpretation**

        NexaPulse AI interprets the forecast and produces
        business recommendations.
        """
    )