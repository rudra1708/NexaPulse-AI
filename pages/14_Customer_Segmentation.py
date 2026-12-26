# ============================================================
# NEXAPULSE AI
# FEATURE 4 — CUSTOMER SEGMENTATION
# ============================================================

import sys
from pathlib import Path
import sqlite3
import warnings

import pandas as pd
import plotly.express as px
import streamlit as st

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")


# ============================================================
# PROJECT PATH
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

DB_PATH = PROJECT_ROOT / "backend" / "nexapulse.db"


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="NexaPulse AI | Customer Segmentation",
    page_icon="👥",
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
    css_path = Path(__file__).parent.parent / "css" / "customer_segmentation.css"
    if css_path.exists():
        with open(css_path, "r", encoding="utf-8") as file:
            css = file.read()
        st.markdown(f"<style>{css}</style>",unsafe_allow_html=True)
    else:
        st.warning(f"Dashboard CSS not found: {css_path}")
load_css()

# ============================================================
# DATABASE FUNCTIONS
# ============================================================

def get_tables():

    connection = sqlite3.connect(DB_PATH)

    try:

        query = """
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
        ORDER BY name
        """

        result = pd.read_sql_query(
            query,
            connection
        )

        return result["name"].tolist()

    finally:

        connection.close()


def load_table(table_name):

    connection = sqlite3.connect(DB_PATH)

    try:

        return pd.read_sql_query(
            f'SELECT * FROM "{table_name}"',
            connection
        )

    finally:

        connection.close()


def get_columns(table_name):

    connection = sqlite3.connect(DB_PATH)

    try:

        result = connection.execute(
            f'PRAGMA table_info("{table_name}")'
        ).fetchall()

        return [
            row[1]
            for row in result
        ]

    finally:

        connection.close()


# ============================================================
# DETECT CUSTOMER TABLE
# ============================================================

def detect_customer_table(tables):

    preferred_tables = [
        "customers",
        "customer",
        "customer_data",
        "customer_analytics",
        "powerbi_customer_analytics"
    ]

    for table in preferred_tables:

        if table in tables:

            return table


    for table in tables:

        columns = [
            column.lower()
            for column in get_columns(table)
        ]

        if (
            "tenure" in columns
            and "monthlycharges" in columns
        ):

            return table


    return None


# ============================================================
# FIND COLUMN
# ============================================================

def find_column(df, candidates):

    column_map = {
        str(column).lower(): column
        for column in df.columns
    }

    for candidate in candidates:

        if candidate.lower() in column_map:

            return column_map[
                candidate.lower()
            ]

    return None


# ============================================================
# RUN K-MEANS
# ============================================================

def run_segmentation(
    dataframe,
    features,
    number_of_clusters
):

    data = dataframe.copy()


    # Convert selected features to numeric

    for feature in features:

        data[feature] = pd.to_numeric(
            data[feature],
            errors="coerce"
        )


    # Remove invalid rows

    valid_data = data.dropna(
        subset=features
    ).copy()


    if len(valid_data) < number_of_clusters:

        raise ValueError(
            "Not enough valid customer records "
            "for the selected number of clusters."
        )


    # ========================================================
    # STANDARDIZATION
    # ========================================================

    scaler = StandardScaler()


    scaled_data = scaler.fit_transform(
        valid_data[features]
    )


    # ========================================================
    # K-MEANS
    # ========================================================

    model = KMeans(
        n_clusters=number_of_clusters,
        random_state=42,
        n_init=10
    )


    valid_data["Cluster"] = model.fit_predict(
        scaled_data
    )


    # ========================================================
    # CLUSTER SUMMARY
    # ========================================================

    summary = (
        valid_data
        .groupby("Cluster")
        .size()
        .reset_index(
            name="customer_count"
        )
    )


    # Average tenure

    if "tenure" in valid_data.columns:

        tenure_values = (
            valid_data
            .groupby("Cluster")["tenure"]
            .mean()
        )

        summary["avg_tenure"] = (
            summary["Cluster"]
            .map(tenure_values)
        )

    else:

        summary["avg_tenure"] = 0


    # Average monthly charges

    if "MonthlyCharges" in valid_data.columns:

        monthly_values = (
            valid_data
            .groupby("Cluster")["MonthlyCharges"]
            .mean()
        )

        summary["avg_monthly_charges"] = (
            summary["Cluster"]
            .map(monthly_values)
        )

    else:

        summary["avg_monthly_charges"] = 0


    # Average total charges

    if "TotalCharges" in valid_data.columns:

        total_values = (
            valid_data
            .groupby("Cluster")["TotalCharges"]
            .mean()
        )

        summary["avg_total_charges"] = (
            summary["Cluster"]
            .map(total_values)
        )

    else:

        summary["avg_total_charges"] = 0


    # ========================================================
    # BUSINESS SEGMENT NAMES
    # ========================================================

    overall_tenure = (
        valid_data["tenure"].mean()
        if "tenure" in valid_data.columns
        else 0
    )


    overall_monthly = (
        valid_data["MonthlyCharges"].mean()
        if "MonthlyCharges" in valid_data.columns
        else 0
    )


    segment_names = []


    for _, row in summary.iterrows():

        if (
            row["avg_tenure"] >= overall_tenure
            and
            row["avg_monthly_charges"]
            >= overall_monthly
        ):

            segment_name = (
                "High-Value Loyal"
            )

        elif (
            row["avg_tenure"]
            >= overall_tenure
        ):

            segment_name = (
                "Loyal Cost-Conscious"
            )

        elif (
            row["avg_monthly_charges"]
            >= overall_monthly
        ):

            segment_name = (
                "Emerging High-Value"
            )

        else:

            segment_name = (
                "New / Low-Value"
            )


        segment_names.append(
            segment_name
        )


    # ========================================================
    # HANDLE DUPLICATE NAMES
    # ========================================================

    used_names = {}

    final_names = []


    for name in segment_names:

        used_names[name] = (
            used_names.get(name, 0) + 1
        )

        count = used_names[name]


        if count == 1:

            final_names.append(name)

        else:

            final_names.append(
                f"{name} {count}"
            )


    summary["Segment"] = final_names


    # Cluster → Segment mapping

    cluster_mapping = dict(
        zip(
            summary["Cluster"],
            summary["Segment"]
        )
    )


    valid_data["Segment"] = (
        valid_data["Cluster"]
        .map(cluster_mapping)
    )


    return (
        valid_data,
        summary,
        scaler,
        model
    )


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="sidebar-brand">
        <div class="sidebar-logo">⚡</div>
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
        <div class="sidebar-section-title">
            MAIN NAVIGATION
        </div>
        """,
        unsafe_allow_html=True
    )
    navigation = [
        ("🏠  Home Dashboard","pages/1_Home_Dashboard.py"),
        ("👥  CRM Management","pages/2_CRM_Management.py"),
        ("📊  Sales Analytics","pages/3_Sales_Analytics.py"),
        ("👤  Customer Analytics","pages/4_Customer_Analytics.py"),
        ("🤖  AI Insights","pages/5_AI_Insights.py"),
        ("📈  Reports","pages/6_Reports.py"),
        ("🖐️  Gesture Control","pages/7_Gesture_Control.py"),
        ("💬  AI Assistant","pages/8_AI_Assistant.py"),
        ("⚙️  Settings","pages/9_Settings.py"),
        ("ℹ️  About NexaPulse AI","pages/10_About.py"),
        ("📈  Sales Forecasting","pages/13_Sales_Forecasting.py")

    ]


    for label, page in navigation:
        if st.button(label,use_container_width=True,key=f"nav_{label}"
        ):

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
            CUSTOMER SEGMENTATION
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <div class="main-title">
        NexaPulse <span>AI</span> Customer Segmentation
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown(
    """
    <div class="subtitle">
        AI-powered customer grouping using
        machine learning and behavioral analytics.
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DATABASE CHECK
# ============================================================

if not DB_PATH.exists():

    st.error(f""" Database not found.Expected location:{DB_PATH}""")
    st.stop()
tables = get_tables()
if not tables:
    st.error(
        "No tables found in nexapulse.db."
    )
    st.stop()


# ============================================================
# CONFIGURATION
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Segmentation <span>Configuration</span>
    </div>
    """,
    unsafe_allow_html=True
)
default_table = detect_customer_table(
    tables
)
default_index = (
    tables.index(default_table)
    if default_table in tables
    else 0
)


config1, config2, config3 = st.columns(
    [1.5, 1.5, 1]
)


with config1:

    selected_table = st.selectbox(
        "Customer Data Table",
        tables,
        index=default_index
    )


df = load_table(
    selected_table
)


if df.empty:

    st.warning(
        "The selected table contains no data."
    )

    st.stop()


# ============================================================
# FIND NUMERIC FEATURES
# ============================================================

preferred_features = [
    "tenure",
    "MonthlyCharges",
    "TotalCharges"
]
available_features = []
for column in preferred_features:
    if column in df.columns:
        numeric_values = pd.to_numeric(
            df[column],
            errors="coerce"
        )
        if numeric_values.notna().sum() > 0:

            available_features.append(
                column
            )
# Fallback numeric columns

if len(available_features) < 2:

    for column in df.columns:

        numeric_values = pd.to_numeric(
            df[column],
            errors="coerce"
        )


        if (
            numeric_values.notna().sum()
            >= max(
                5,
                int(len(df) * 0.5)
            )
        ):

            if column not in available_features:

                available_features.append(
                    column
                )


with config2:

    selected_features = st.multiselect(
        "Segmentation Features",
        available_features,
        default=available_features[:3]
    )


with config3:

    number_of_clusters = st.slider(
        "Number of Segments",
        min_value=2,
        max_value=6,
        value=4
    )


if len(selected_features) < 2:

    st.warning(
        "Select at least two numeric features."
    )

    st.stop()


# ============================================================
# RUN MODEL
# ============================================================

if st.button(
    "Run Customer Segmentation",
    type="primary",
    use_container_width=True
):

    try:

        with st.spinner(
            "Training customer segmentation model..."
        ):

            (
                segmented,
                summary,
                scaler,
                model
            ) = run_segmentation(
                df,
                selected_features,
                number_of_clusters
            )


        st.session_state[
            "segmented_customers"
        ] = segmented


        st.session_state[
            "segment_summary"
        ] = summary


        st.session_state[
            "segment_features"
        ] = selected_features


        st.session_state[
            "segment_model"
        ] = model


        st.success(
            "Customer segmentation completed successfully."
        )


    except Exception as error:

        st.error(
            f"Segmentation failed: {error}"
        )

        st.stop()


# ============================================================
# SHOW INITIAL STATE
# ============================================================

if (
    "segmented_customers"
    not in st.session_state
):

    st.markdown(
        """
        <div class="info-box"
             style="
                margin-top:35px;
                text-align:center;
             ">

        <div style="
                font-size:23px;
                font-weight:800;
                color:white;
            ">
                Ready to Segment Customers
        </div>
        <div style="
                color:#8f9aaa;
                margin-top:10px;
            ">
                Select your customer features and
                number of segments, then run the
                machine learning model.
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.stop()


# ============================================================
# LOAD RESULTS
# ============================================================

segmented = st.session_state[
    "segmented_customers"
]


summary = st.session_state[
    "segment_summary"
]


# ============================================================
# KPI VALUES
# ============================================================

total_customers = len(
    segmented
)


total_segments = (
    segmented["Segment"]
    .nunique()
)


average_tenure = (
    segmented["tenure"].mean()
    if "tenure" in segmented.columns
    else 0
)


average_monthly = (
    segmented["MonthlyCharges"].mean()
    if "MonthlyCharges"
    in segmented.columns
    else 0
)


# ============================================================
# KPI CARDS
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Segmentation <span>Overview</span>
    </div>
    """,
    unsafe_allow_html=True
)


kpi_values = [

    (
        "Customers Analyzed",
        f"{total_customers:,}"
    ),

    (
        "Customer Segments",
        f"{total_segments}"
    ),

    (
        "Average Tenure",
        f"{average_tenure:.2f} months"
    ),

    (
        "Average Monthly Charges",
        f"{average_monthly:,.2f}"
    )

]


kpi_columns = st.columns(4)


for index, (
    title,
    value
) in enumerate(kpi_values):

    with kpi_columns[index]:

        st.markdown(
            f"""
            <div class="metric-card">

            <div class="metric-title">
                    {title}
            </div>

            <div class="metric-value">
                    {value}
            </div>

            <div class="metric-line"></div>

            </div>
            """,
            unsafe_allow_html=True
        )


# ============================================================
# CHART 1
# SEGMENT DISTRIBUTION
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Customer <span>Segment Distribution</span>
    </div>
    """,
    unsafe_allow_html=True
)


distribution = (
    segmented["Segment"]
    .value_counts()
    .reset_index()
)


distribution.columns = [
    "Segment",
    "Customers"
]


fig_distribution = px.bar(
    distribution,
    x="Segment",
    y="Customers",
    text="Customers",
    title="Customers by Segment"
)


fig_distribution.update_traces(
    textposition="outside"
)


fig_distribution.update_layout(
    template="plotly_dark",

    paper_bgcolor="rgba(0,0,0,0)",

    plot_bgcolor="rgba(0,0,0,0)",

    font=dict(
        family="Arial",
        color="#E8EDF3"
    ),

    margin=dict(
        l=60,
        r=30,
        t=60,
        b=80
    ),

    xaxis_title="Customer Segment",

    yaxis_title="Number of Customers",

    xaxis=dict(
        showgrid=False,
        automargin=True
    ),

    yaxis=dict(
        gridcolor="rgba(255,255,255,0.10)",
        automargin=True
    )
)


with st.container(border=True):

    st.plotly_chart(
        fig_distribution,
        use_container_width=True,
        key="segment_distribution_chart"
    )


# ============================================================
# SECOND ROW
# ============================================================

left_chart, right_chart = st.columns(2)


# ============================================================
# CHART 2
# TENURE VS MONTHLY CHARGES
# ============================================================

with left_chart:

    st.markdown(
        """
        <div class="section-title">
            Customer <span>Behavior</span>
        </div>
        """,
        unsafe_allow_html=True
    )


    if (
        "tenure" in segmented.columns
        and
        "MonthlyCharges"
        in segmented.columns
    ):

        fig_scatter = px.scatter(
            segmented,
            x="tenure",
            y="MonthlyCharges",
            color="Segment",
            title="Tenure vs Monthly Charges"
        )


        fig_scatter.update_layout(
            template="plotly_dark",

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)",

            font=dict(
                family="Arial",
                color="#E8EDF3"
            ),

            margin=dict(
                l=60,
                r=25,
                t=60,
                b=75
            ),

            xaxis_title="Account Tenure (Months)",

            yaxis_title="Monthly Charges",

            xaxis=dict(
                showgrid=False,
                automargin=True
            ),

            yaxis=dict(
                gridcolor="rgba(255,255,255,0.10)",
                automargin=True
            )
        )


        with st.container(border=True):

            st.plotly_chart(
                fig_scatter,
                use_container_width=True,
                key="tenure_monthly_scatter"
            )


    else:

        st.info(
            "Tenure and MonthlyCharges "
            "are required for this chart."
        )


# ============================================================
# CHART 3
# SEGMENT CHARACTERISTICS
# ============================================================

with right_chart:

    st.markdown(
        """
        <div class="section-title">
            Segment <span>Characteristics</span>
        </div>
        """,
        unsafe_allow_html=True
    )


    metric_columns = [

        column

        for column in [

            "avg_tenure",

            "avg_monthly_charges",

            "avg_total_charges"

        ]

        if column in summary.columns
    ]


    if metric_columns:

        long_summary = summary.melt(
            id_vars=["Segment"],
            value_vars=metric_columns,
            var_name="Metric",
            value_name="Value"
        )


        long_summary["Metric"] = (
            long_summary["Metric"]
            .map({

                "avg_tenure":
                    "Average Tenure",

                "avg_monthly_charges":
                    "Average Monthly Charges",

                "avg_total_charges":
                    "Average Total Charges"

            })
        )


        fig_characteristics = px.bar(
            long_summary,
            x="Segment",
            y="Value",
            color="Metric",
            barmode="group",
            title="Segment Characteristics"
        )


        fig_characteristics.update_layout(
            template="plotly_dark",

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)",

            font=dict(
                family="Arial",
                color="#E8EDF3"
            ),

            margin=dict(
                l=60,
                r=25,
                t=60,
                b=80
            ),

            xaxis_title="Customer Segment",

            yaxis_title="Average Value",

            xaxis=dict(
                showgrid=False,
                automargin=True
            ),

            yaxis=dict(
                gridcolor="rgba(255,255,255,0.10)",
                automargin=True
            )
        )


        with st.container(border=True):

            st.plotly_chart(
                fig_characteristics,
                use_container_width=True,
                key="segment_characteristics_chart"
            )


    else:

        st.info(
            "Segment statistics are not available."
        )


# ============================================================
# SEGMENT FILTER
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Explore <span>Customer Segments</span>
    </div>
    """,
    unsafe_allow_html=True
)


segment_options = [

    "All Segments"

] + sorted(

    segmented["Segment"]
    .dropna()
    .unique()
    .tolist()

)


selected_segment = st.selectbox(
    "Select Segment",
    segment_options
)


if selected_segment == "All Segments":

    filtered_customers = (
        segmented.copy()
    )

else:

    filtered_customers = (
        segmented[
            segmented["Segment"]
            == selected_segment
        ].copy()
    )


# ============================================================
# FILTERED SEGMENT KPIs
# ============================================================

filtered_count = len(
    filtered_customers
)


filtered_tenure = (

    filtered_customers["tenure"].mean()

    if "tenure"
    in filtered_customers.columns

    else 0
)


filtered_monthly = (

    filtered_customers[
        "MonthlyCharges"
    ].mean()

    if "MonthlyCharges"
    in filtered_customers.columns

    else 0
)


filtered_total = (

    filtered_customers[
        "TotalCharges"
    ].mean()

    if "TotalCharges"
    in filtered_customers.columns

    else 0
)


filtered_kpis = [

    (
        "Customers",
        f"{filtered_count:,}"
    ),

    (
        "Average Tenure",
        f"{filtered_tenure:.2f}"
    ),

    (
        "Average Monthly Charges",
        f"{filtered_monthly:,.2f}"
    ),

    (
        "Average Total Charges",
        f"{filtered_total:,.2f}"
    )

]


filtered_columns = st.columns(4)


for index, (
    title,
    value
) in enumerate(filtered_kpis):

    with filtered_columns[index]:

        st.markdown(
            f"""
            <div class="metric-card">

            <div class="metric-title">
                    {title}
            </div>

            <div class="metric-value">
                    {value}
            </div>

            </div>
            """,
            unsafe_allow_html=True
        )


# ============================================================
# CUSTOMER TABLE
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Customer <span>Segment Details</span>
    </div>
    """,
    unsafe_allow_html=True
)


customer_id_column = find_column(
    filtered_customers,
    [
        "customerID",
        "customer_id",
        "customerId",
        "id"
    ]
)


display_columns = []


if customer_id_column:

    display_columns.append(
        customer_id_column
    )


for column in ["tenure","MonthlyCharges","TotalCharges","Contract","InternetService","PaymentMethod","Churn","Segment"]:
    if (column in filtered_customers.columns and
        column not in display_columns
    ):

        display_columns.append(
            column
        )


if not display_columns:

    display_columns = (
        filtered_customers.columns.tolist()
    )


with st.container(border=True):

    st.dataframe(
        filtered_customers[
            display_columns
        ],
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# AI BUSINESS INSIGHTS
# ============================================================

st.markdown(
    """
    <div class="section-title">
        AI <span>Business Insights</span>
    </div>
    """,
    unsafe_allow_html=True
)


largest_segment_row = summary.loc[summary["customer_count"].idxmax()]
largest_segment = (largest_segment_row["Segment"])
largest_count = int(largest_segment_row["customer_count"])
largest_percentage = (largest_count/max(total_customers, 1)) * 100
highest_monthly_row = summary.loc[summary[ "avg_monthly_charges" ].idxmax()]
longest_tenure_row = summary.loc[summary["avg_tenure"].idxmax()]
st.markdown(
    f"""
    <div class="info-box">

    <b style="color:#21c7c7;">
            NexaPulse AI Segment Analysis
    </b>

    <br><br>

    <b>Largest customer segment:</b>

        {largest_segment}

        ({largest_count:,} customers,
        {largest_percentage:.1f}% of analyzed customers).

    <br><br>

    <b>Highest monthly-value segment:</b>

        {highest_monthly_row["Segment"]}

        with average monthly charges of

        {highest_monthly_row["avg_monthly_charges"]:,.2f}.

    <br><br>

    <b>Longest-tenure segment:</b>

        {longest_tenure_row["Segment"]}

        with an average tenure of

        {longest_tenure_row["avg_tenure"]:.2f} months.

    <br><br>

    <b>Recommended strategy:</b>

        Prioritize retention programs for loyal customers,
        targeted offers for emerging high-value customers,
        and onboarding campaigns for new or low-value customers.

    </div>
    """,
    unsafe_allow_html=True
)

with st.expander(
    "View Machine Learning Methodology"
):

    st.markdown(
        """
        ### Customer Segmentation Pipeline

        **1. Data Source**

        Customer data is loaded directly from
        `backend/nexapulse.db`.

        **2. Feature Selection**

        Numeric customer behavior features such as
        tenure, MonthlyCharges and TotalCharges
        are selected.

        **3. Data Preprocessing**

        Missing or invalid numeric values are removed.

        **4. Standardization**

        `StandardScaler` normalizes the selected
        features so that different units do not
        dominate the clustering process.

        **5. K-Means Clustering**

        K-Means groups customers according to
        similarity in their selected behavioral
        characteristics.

        **6. Segment Profiling**

        Each cluster is analyzed using customer
        count, average tenure, monthly charges
        and total charges.

        **7. Business Interpretation**

        Cluster characteristics are converted into
        meaningful business-oriented customer segments.
        """
    )


# ============================================================
# CLUSTER STATISTICS
# ============================================================

with st.expander(
    "View Cluster Statistics"
):

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div style="
        margin-top:35px;
        padding:18px;
        text-align:center;
        color:#667085;
        font-size:11px;
        border-top:
            1px solid rgba(255,255,255,0.06);
    ">
        NexaPulse AI • Feature 4 •
        Customer Segmentation
    </div>
    """,
    unsafe_allow_html=True
)
