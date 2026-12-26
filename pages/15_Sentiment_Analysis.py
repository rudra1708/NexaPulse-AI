# ============================================================
# 15_Sentiment_Analysis.py
# NexaPulse AI - Feature 5
# Customer Sentiment Analysis
# ============================================================

import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px


# ============================================================
# PROJECT PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

# ============================================================
# LOAD CSS
# ============================================================

def load_css():

    css_path = Path(__file__).parent.parent / "css" / "sentiment_analysis.css"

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
# SERVICE IMPORT
# ============================================================

try:

    from backend.services.sentiment_analysis_service import (
        load_reviews,
        find_text_column,
        analyze_all_reviews,
        get_sentiment_summary,
        get_sentiment_percentage,
        get_positive_reviews,
        get_negative_reviews,
        get_average_confidence,
        generate_sentiment_insights
    )

    SERVICE_AVAILABLE = True

except Exception as e:

    SERVICE_AVAILABLE = False
    SERVICE_ERROR = str(e)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NexaPulse AI | Sentiment Analysis",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# SESSION STATE
# ============================================================

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

if "sidebar_open" not in st.session_state:
    st.session_state.sidebar_open = True


# ============================================================
# THEME
# ============================================================

dark_theme = st.session_state.theme == "dark"




# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="sidebar-brand">
        <div class="sidebar-brand-title">
                NexaPulse AI
        </div>
        <div class="sidebar-brand-subtitle">
                Intelligent Business Intelligence
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-section">Main</div>',
        unsafe_allow_html=True
    )

    if st.button(
        "Home Dashboard",
        use_container_width=True
    ):
        st.switch_page(
            "pages/1_Home_Dashboard.py"
        )

    if st.button(
        "CRM Management",
        use_container_width=True
    ):
        st.switch_page(
            "pages/2_CRM_Management.py"
        )

    if st.button(
        "Sales Analytics",
        use_container_width=True
    ):
        st.switch_page(
            "pages/3_Sales_Analytics.py"
        )

    if st.button(
        "Customer Analytics",
        use_container_width=True
    ):
        st.switch_page(
            "pages/4_Customer_Analytics.py"
        )

    st.markdown(
        '<div class="sidebar-section">AI & Analytics</div>',
        unsafe_allow_html=True
    )

    if st.button(
        "AI Insights",
        use_container_width=True
    ):
        st.switch_page(
            "pages/5_AI_Insights.py"
        )

    if st.button(
        "Reports",
        use_container_width=True
    ):
        st.switch_page(
            "pages/6_Reports.py"
        )

    if st.button(
        "Gesture Control",
        use_container_width=True
    ):
        st.switch_page(
            "pages/7_Gesture_Control.py"
        )

    if st.button(
        "AI Assistant",
        use_container_width=True
    ):
        st.switch_page(
            "pages/8_AI_Assistant.py"
        )

    st.markdown(
        '<div class="sidebar-section">Advanced Features</div>',
        unsafe_allow_html=True
    )

    if st.button(
        "AI Dashboard Generator",
        use_container_width=True
    ):
        st.switch_page(
            "pages/11_AI_Dashboard_Generator.py"
        )

    if st.button(
        "Churn Analytics",
        use_container_width=True
    ):
        st.switch_page(
            "pages/12_Churn_Analytics.py"
        )

    if st.button(
        "Sales Forecasting",
        use_container_width=True
    ):
        st.switch_page(
            "pages/13_Sales_Forecasting.py"
        )

    if st.button(
        "Customer Segmentation",
        use_container_width=True
    ):
        st.switch_page(
            "pages/14_Customer_Segmentation.py"
        )

    if st.button(
        "Sentiment Analysis",
        use_container_width=True
    ):
        st.switch_page(
            "pages/15_Sentiment_Analysis.py"
        )

    if st.button(
        "AI Business Recommendations",
        use_container_width=True
    ):
        st.switch_page(
            "pages/16_AI_Business_Recommendations.py"
        )

    if st.button(
        "AI Report Generator",
        use_container_width=True
    ):
        st.switch_page(
            "pages/17_AI_Report_Generator.py"
        )

    if st.button(
        "Dashboard Modifier",
        use_container_width=True
    ):
        st.switch_page(
            "pages/18_Dashboard_Modifier.py"
        )


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <div class="page-header">

    <div class="page-title">
            Customer <span>Sentiment</span> Analysis
    </div>

    <div class="page-subtitle">
            Transformer-powered analysis of customer feedback
            and business sentiment.
    </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SERVICE CHECK
# ============================================================

if not SERVICE_AVAILABLE:

    st.markdown(
        f"""
        <div class="card">

        <div class="card-title">
                Sentiment Service Error
        </div>

        <div class="card-subtitle">
                The sentiment analysis service could not be loaded.
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.error(SERVICE_ERROR)

    st.stop()


# ============================================================
# LOAD REVIEWS
# ============================================================

try:

    reviews_df = load_reviews()

except Exception as e:

    st.error(
        f"Unable to load reviews from database: {e}"
    )

    st.stop()


# ============================================================
# CHECK DATABASE
# ============================================================

if reviews_df.empty:

    st.markdown(
        """
        <div class="card">

        <div class="card-title">
                No Review Data
        </div>

        <div class="card-subtitle">
                The reviews table does not contain any records.
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.stop()


# ============================================================
# DETECT TEXT COLUMN
# ============================================================

text_column = find_text_column(
    reviews_df
)


# ============================================================
# DATABASE STATUS
# ============================================================

col_status1, col_status2 = st.columns(
    [4, 1]
)

with col_status1:

    if text_column:

        st.markdown(
            """
            <span class="status-online">
                ● Sentiment Engine Ready
            </span>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            """
            <span class="status-warning">
                ● Review Text Column Not Found
            </span>
            """,
            unsafe_allow_html=True
        )


with col_status2:

    st.markdown(
        f"""
        <div style="text-align:right;color:#64748b;font-size:12px;">
            Reviews: <b style="color:#e2e8f0;">
            {len(reviews_df):,}
            </b>
        </div>
        """,
        unsafe_allow_html=True
    )


if not text_column:

    st.markdown(
        """
        <div class="card">

        <div class="card-title">
                Review Text Not Found
        </div>

        <div class="card-subtitle">
                The reviews table was loaded, but no supported
                text column was detected.
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write(
        "Available columns:"
    )

    st.code(
        ", ".join(
            reviews_df.columns.tolist()
        )
    )

    st.stop()


# ============================================================
# DATABASE INFORMATION
# ============================================================

with st.expander(
    "Database Information",
    expanded=False
):

    info_col1, info_col2, info_col3 = st.columns(3)

    with info_col1:

        st.metric(
            "Review Records",
            f"{len(reviews_df):,}"
        )

    with info_col2:

        st.metric(
            "Text Column",
            text_column
        )

    with info_col3:

        st.metric(
            "Database",
            "nexapulse.db"
        )


# ============================================================
# RUN SENTIMENT ANALYSIS
# ============================================================

if "sentiment_results" not in st.session_state:

    st.session_state.sentiment_results = None


run_analysis = st.button(
    "Analyze Customer Sentiment",
    use_container_width=True
)


if run_analysis:

    with st.spinner(
        "Analyzing customer feedback with Transformer NLP..."
    ):

        try:

            result_df = analyze_all_reviews()

            st.session_state.sentiment_results = result_df

        except Exception as e:

            st.error(
                f"Sentiment analysis failed: {e}"
            )

            st.stop()


# ============================================================
# USE RESULTS
# ============================================================

if st.session_state.sentiment_results is not None:

    sentiment_df = (
        st.session_state.sentiment_results.copy()
    )

else:

    # Analyze automatically on first page load
    with st.spinner(
        "Preparing sentiment analysis..."
    ):

        try:

            sentiment_df = analyze_all_reviews()

            st.session_state.sentiment_results = (
                sentiment_df
            )

        except Exception as e:

            st.error(
                f"Sentiment analysis failed: {e}"
            )

            st.stop()


# ============================================================
# SENTIMENT NORMALIZATION
# ============================================================

def normalize_sentiment(value):

    value = str(value).upper()

    if value in [
        "POSITIVE",
        "LABEL_1"
    ]:
        return "Positive"

    if value in [
        "NEGATIVE",
        "LABEL_0"
    ]:
        return "Negative"

    if value in [
        "NEUTRAL"
    ]:
        return "Neutral"

    return value


sentiment_df["Sentiment"] = (
    sentiment_df["Sentiment"]
    .apply(normalize_sentiment)
)


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_reviews = len(
    sentiment_df
)

positive_count = (
    sentiment_df["Sentiment"]
    .eq("Positive")
    .sum()
)

negative_count = (
    sentiment_df["Sentiment"]
    .eq("Negative")
    .sum()
)

neutral_count = (
    sentiment_df["Sentiment"]
    .eq("Neutral")
    .sum()
)

average_confidence = round(
    sentiment_df["Confidence"].mean(),
    2
)

positive_percentage = (
    positive_count / total_reviews * 100
    if total_reviews
    else 0
)

negative_percentage = (
    negative_count / total_reviews * 100
    if total_reviews
    else 0
)


# ============================================================
# KPI SECTION
# ============================================================

st.markdown(
    """
    <div class="card-title"
         style="margin-top:18px;margin-bottom:14px;">
        Sentiment Overview
    </div>
    """,
    unsafe_allow_html=True
)


k1, k2, k3, k4, k5 = st.columns(5)


with k1:

    st.markdown(
        f"""
        <div class="kpi-card">

        <div class="kpi-label">
                Total Reviews
        </div>

        <div class="kpi-value">
                {total_reviews:,}
        </div>

        <div class="kpi-description">
                Analyzed feedback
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
                Positive
        </div>

        <div class="kpi-value">
                {positive_percentage:.1f}%
        </div>

        <div class="kpi-description">
                {positive_count:,} reviews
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
                Negative
        </div>

        <div class="kpi-value">
                {negative_percentage:.1f}%
        </div>

        <div class="kpi-description">
                {negative_count:,} reviews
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
                Neutral
        </div>
        <div class="kpi-value">
                {neutral_count:,}
        </div>
        <div class="kpi-description">
                Neutral feedback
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
                Model Confidence
        </div>

        <div class="kpi-value">
                {average_confidence:.1f}%
        </div>

        <div class="kpi-description">
                Average prediction confidence
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# CHART DATA
# ============================================================

summary_df = (
    sentiment_df["Sentiment"]
    .value_counts()
    .reset_index()
)

summary_df.columns = [
    "Sentiment",
    "Count"
]


# ============================================================
# CHART ROW 1
# ============================================================

chart_col1, chart_col2 = st.columns(
    2,
    gap="medium"
)


# ============================================================
# SENTIMENT DISTRIBUTION
# ============================================================

with chart_col1:

    st.markdown(
        """
        <div class="card">

        <div class="card-title">
                Sentiment Distribution
        </div>

        <div class="card-subtitle">
                Overall distribution of customer sentiment.
        </div>
        </div>

        """,
        unsafe_allow_html=True
    )

    fig = px.bar(
        summary_df,
        x="Sentiment",
        y="Count",
        text="Count"
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        height=360,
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
            title="Sentiment",
            showgrid=False
        ),
        yaxis=dict(
            title="Number of Reviews",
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
# SENTIMENT DONUT
# ============================================================

with chart_col2:

    st.markdown(
        """
        <div class="card">

        <div class="card-title">
                Customer Sentiment Breakdown
        </div>

        <div class="card-subtitle">
                Percentage share of customer feedback.
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    fig = px.pie(
        summary_df,
        names="Sentiment",
        values="Count",
        hole=0.58
    )

    fig.update_layout(
        height=360,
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
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.05,
            xanchor="center",
            x=0.5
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
# CONFIDENCE DISTRIBUTION
# ============================================================

left, right = st.columns(
    2,
    gap="medium"
)


with left:

    st.markdown(
        """
        <div class="card">

        <div class="card-title">
                Prediction Confidence
        </div>

        <div class="card-subtitle">
                Confidence distribution of Transformer predictions.
        </div>
        </div>

        """,
        unsafe_allow_html=True
    )

    confidence_df = sentiment_df[
        ["Confidence"]
    ].copy()

    fig = px.histogram(
        confidence_df,
        x="Confidence",
        nbins=10
    )

    fig.update_layout(
        height=330,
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
            title="Confidence (%)",
            gridcolor="#20384e"
        ),
        yaxis=dict(
            title="Reviews",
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
# SENTIMENT FILTER
# ============================================================

with right:

    st.markdown(
        """
        <div class="card">

            <div class="card-title">
                Review Explorer
            </div>

            <div class="card-subtitle">
                Filter customer feedback by sentiment.
            </div>

        """,
        unsafe_allow_html=True
    )

    sentiment_filter = st.selectbox(
        "Select sentiment",
        [
            "All",
            "Positive",
            "Negative",
            "Neutral"
        ]
    )

    if sentiment_filter == "All":

        filtered_reviews = (
            sentiment_df.copy()
        )

    else:

        filtered_reviews = sentiment_df[
            sentiment_df["Sentiment"]
            == sentiment_filter
        ].copy()


    display_columns = [
        text_column,
        "Sentiment",
        "Confidence"
    ]

    display_columns = [
        column
        for column in display_columns
        if column in filtered_reviews.columns
    ]


    st.dataframe(
        filtered_reviews[
            display_columns
        ].head(100),
        use_container_width=True,
        hide_index=True
    )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )


# ============================================================
# BUSINESS INSIGHTS
# ============================================================

st.markdown(
    """
    <div class="card">

    <div class="card-title">
            AI Business Insights
    </div>

    <div class="card-subtitle">
            Business interpretation generated from customer
            sentiment results.
    </div>

    """,
    unsafe_allow_html=True
)


try:

    insights = generate_sentiment_insights()

except Exception:

    insights = []


if insights:

    for insight in insights:

        st.markdown(
            f"""
            <div class="insight">
                {insight}
            </div>
            """,
            unsafe_allow_html=True
        )

else:

    if positive_percentage > negative_percentage:

        st.markdown(
            f"""
            <div class="insight">
                Customer feedback is currently more positive
                than negative, with {positive_percentage:.1f}%
                positive sentiment.
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"""
            <div class="insight">
                Negative sentiment requires attention, with
                {negative_percentage:.1f}% of analyzed feedback
                classified as negative.
            </div>
            """,
            unsafe_allow_html=True
        )


st.markdown(
    "</div>",
    unsafe_allow_html=True
)


# ============================================================
# NEGATIVE FEEDBACK SECTION
# ============================================================

negative_reviews = sentiment_df[
    sentiment_df["Sentiment"]
    == "Negative"
].copy()


if not negative_reviews.empty:

    st.markdown(
        """
        <div class="card">

        <div class="card-title">
                Negative Customer Feedback
        </div>

        <div class="card-subtitle">
                Reviews requiring business attention.
        </div>

        """,
        unsafe_allow_html=True
    )

    negative_columns = [
        text_column,
        "Confidence"
    ]

    negative_columns = [
        column
        for column in negative_columns
        if column in negative_reviews.columns
    ]

    st.dataframe(
        negative_reviews[
            negative_columns
        ].head(50),
        use_container_width=True,
        hide_index=True
    )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )


# ============================================================
# METHODOLOGY
# ============================================================

with st.expander(
    "Feature 5 — Methodology"
):

    st.markdown(
        """
        ### Sentiment Analysis Pipeline

        **1. Data Collection**

        Customer reviews are loaded from the existing
        `backend/nexapulse.db` SQLite database.

        **2. Text Detection**

        The application automatically identifies the review
        text column.

        **3. Transformer NLP**

        Hugging Face Transformers performs sentiment
        classification on the customer feedback.

        **4. Sentiment Classification**

        Reviews are classified into:

        - Positive
        - Negative
        - Neutral

        **5. Confidence Analysis**

        The model confidence score is recorded for every
        prediction.

        **6. Business Insights**

        Sentiment statistics are converted into actionable
        business insights.

        **7. Decision Support**

        Negative feedback can be investigated to identify
        customer-experience problems and retention risks.
        """
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        NexaPulse AI • Customer Sentiment Intelligence •
        Transformer NLP Engine • v1.0
    </div>
    """,
    unsafe_allow_html=True
)