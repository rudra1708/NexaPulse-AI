import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="NexaPulse AI | Customer Analytics",
    page_icon="👤",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# SESSION STATE
# ============================================================

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "theme" not in st.session_state:
    st.session_state.theme = "dark"


# ============================================================
# LOAD CSS
# ============================================================

def load_css():

    css_path = (
        Path(__file__).parent.parent
        / "css"
        / "customer_analytics.css"
    )

    if css_path.exists():

        with open(css_path, "r", encoding="utf-8") as file:
            css = file.read()

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )

    else:

        st.warning(
            f"Customer Analytics CSS not found: {css_path}"
        )


load_css()


# ============================================================
# THEME COLORS
# ============================================================

if st.session_state.theme == "dark":

    BG_COLOR = "#08111f"
    CARD_COLOR = "#0d1a2d"
    TEXT_COLOR = "#dbe4f0"
    MUTED_COLOR = "#8fa3bd"
    GRID_COLOR = "rgba(120,140,170,0.12)"
    PRIMARY = "#3b82f6"
    SECONDARY = "#00a6a6"

else:

    BG_COLOR = "#f5f8fc"
    CARD_COLOR = "#ffffff"
    TEXT_COLOR = "#172033"
    MUTED_COLOR = "#64748b"
    GRID_COLOR = "rgba(80,100,130,0.12)"
    PRIMARY = "#2563eb"
    SECONDARY = "#00a6a6"


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    # --------------------------------------------------------
    # BRAND
    # --------------------------------------------------------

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


    # --------------------------------------------------------
    # MAIN NAVIGATION
    # --------------------------------------------------------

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
        key="customer_home",
        use_container_width=True
    ):
        st.switch_page("pages/1_Home_Dashboard.py")


    if st.button(
        "👥  CRM Management",
        key="customer_crm",
        use_container_width=True
    ):
        st.switch_page("pages/2_CRM_Management.py")


    if st.button(
        "📊  Sales Analytics",
        key="customer_sales",
        use_container_width=True
    ):
        st.switch_page("pages/3_Sales_Analytics.py")


    if st.button(
        "👤  Customer Analytics",
        key="customer_current",
        use_container_width=True
    ):
        st.rerun()


    if st.button(
        "🤖  AI Insights",
        key="customer_ai",
        use_container_width=True
    ):
        st.switch_page("pages/5_AI_Insights.py")


    if st.button(
        "📈  Reports",
        key="customer_reports",
        use_container_width=True
    ):
        st.switch_page("pages/6_Reports.py")


    if st.button(
        "🖐️  Gesture Control",
        key="customer_gesture",
        use_container_width=True
    ):
        st.switch_page("pages/7_Gesture_Control.py")


    if st.button(
        "💬  AI Assistant",
        key="customer_assistant",
        use_container_width=True
    ):
        st.switch_page("pages/8_AI_Assistant.py")


    if st.button(
        "⚙️  Settings",
        key="customer_settings",
        use_container_width=True
    ):
        st.switch_page("pages/9_Settings.py")


    if st.button(
        "ℹ️  About NexaPulse AI",
        key="customer_about",
        use_container_width=True
    ):
        st.switch_page("pages/10_About.py")


    # --------------------------------------------------------
    # SYSTEM
    # --------------------------------------------------------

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
# PAGE HEADER
# ============================================================

st.markdown(
    """
    <div class="page-header">
    <div class="page-header-content">
    <div class="page-title">
                Customer <span>Analytics</span>
    </div>
    <div class="page-subtitle">
                Analyze customer behavior, revenue contribution, order activity and satisfaction.
    </div>

    

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DEMO CUSTOMER DATA
# ============================================================

customer_data = pd.DataFrame({

    "Customer": [
        "John Doe", "Jane Smith", "Bob Johnson", "Alice Lee",
        "David Williams", "Sarah Brown", "Michael Rodriguez",
        "Emily Davis", "Olivia Wilson", "Jessica Taylor",
        "Daniel Anderson", "Sophia Thomas", "Matthew Jackson",
        "Emma White", "James Harris", "Ava Martin",
        "William Thompson"
    ],

    "Segment": [
        "Premium", "Standard", "Enterprise", "Premium",
        "Standard", "Enterprise", "Premium", "Standard",
        "Enterprise", "Premium", "Standard", "Enterprise",
        "Premium", "Standard", "Enterprise", "Premium",
        "Standard"
    ],

    "City": [
        "Delhi", "Mumbai", "Bangalore", "Kanpur",
        "Pune", "Lucknow", "Delhi", "Mumbai",
        "Bangalore", "Hyderabad", "Pune", "Lucknow",
        "Delhi", "Mumbai", "Kanpur", "Hyderabad",
        "Bangalore"
    ],

    "Revenue": [
        10000, 20000, 30000, 40000, 50000, 60000,
        70000, 80000, 90000, 100000, 110000, 120000,
        130000, 140000, 150000, 160000, 170000
    ],

    "Orders": [
        10, 20, 30, 40, 50, 60, 70, 80, 90,
        100, 110, 120, 130, 140, 150, 160, 170
    ],

    "Customer Rating": [
        4.2, 4.6, 4.1, 4.8, 4.4, 4.7, 4.9, 4.3,
        4.5, 4.8, 4.1, 4.6, 4.9, 4.4, 4.7, 4.8, 4.3
    ]
})
# ============================================================
# FILTER SECTION
# ============================================================
st.markdown(
    """
    <div class="section-title">
        Customer Filters
    </div>
    """,
    unsafe_allow_html=True
)


filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(
    [1.3, 1.3, 1.3, 0.8]
)


with filter_col1:

    selected_segment = st.multiselect(
        "Customer Segment",
        options=sorted(customer_data["Segment"].unique()),
        default=sorted(customer_data["Segment"].unique()),
        key="customer_segment_filter"
    )


with filter_col2:

    selected_city = st.multiselect(
        "City",
        options=sorted(customer_data["City"].unique()),
        default=sorted(customer_data["City"].unique()),
        key="customer_city_filter"
    )


with filter_col3:

    rating_range = st.slider(
        "Rating",
        min_value=4.0,
        max_value=5.0,
        value=(4.0, 5.0),
        step=0.1,
        key="customer_rating_filter"
    )


with filter_col4:

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "↻ Reset",
        use_container_width=True,
        key="customer_reset"
    ):

        st.session_state.customer_segment_filter = sorted(
            customer_data["Segment"].unique()
        )

        st.session_state.customer_city_filter = sorted(
            customer_data["City"].unique()
        )

        st.session_state.customer_rating_filter = (4.0, 5.0)

        st.rerun()


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_data = customer_data[
    customer_data["Segment"].isin(selected_segment)
    &
    customer_data["City"].isin(selected_city)
    &
    customer_data["Customer Rating"].between(
        rating_range[0],
        rating_range[1]
    )
].copy()


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_customers = len(filtered_data)

total_revenue = filtered_data["Revenue"].sum()

total_orders = filtered_data["Orders"].sum()

average_rating = (
    filtered_data["Customer Rating"].mean()
    if not filtered_data.empty
    else 0
)


# ============================================================
# KPI CARDS
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Customer Performance
    </div>
    """,
    unsafe_allow_html=True
)


kpi1, kpi2, kpi3, kpi4 = st.columns(4)


with kpi1:

    st.markdown(
        f"""
        <div class="dashboard-card kpi-card">

        <div class="kpi-icon">
                👥
        </div>

        <div class="kpi-label">
                TOTAL CUSTOMERS
        </div>

        <div class="kpi-value">
                {total_customers:,}
        </div>

        <div class="kpi-subtitle">
                Active customer records
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


with kpi2:

    st.markdown(
        f"""
        <div class="dashboard-card kpi-card">

        <div class="kpi-icon">
                ₹
        </div>

        <div class="kpi-label">
                TOTAL REVENUE
        </div>

        <div class="kpi-value">
                ₹{total_revenue:,.0f}
        </div>

        <div class="kpi-subtitle">
                Customer-generated revenue
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


with kpi3:

    st.markdown(
        f"""
        <div class="dashboard-card kpi-card">

        <div class="kpi-icon">
                🛒
        </div>

        <div class="kpi-label">
                TOTAL ORDERS
        </div>

        <div class="kpi-value">
                {total_orders:,}
        </div>

        <div class="kpi-subtitle">
                Orders from customers
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


with kpi4:

    st.markdown(
        f"""
        <div class="dashboard-card kpi-card">

        <div class="kpi-icon">
                ⭐
        </div>

        <div class="kpi-label">
                AVG RATING
        </div>

        <div class="kpi-value">
                {average_rating:.1f}/5
        </div>

        <div class="kpi-subtitle">
                Customer satisfaction
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# NO DATA MESSAGE
# ============================================================

if filtered_data.empty:

    st.warning(
        "No customers match the selected filters."
    )

    st.stop()


# ============================================================
# COMMON PLOTLY SETTINGS
# ============================================================

plot_config = {

    "displayModeBar": False,

    "responsive": True
}


def apply_chart_layout(fig, y_title):

    fig.update_layout(

        height=400,

        margin=dict(
            l=10,
            r=10,
            t=30,
            b=10
        ),

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(
            color=TEXT_COLOR
        ),

        xaxis=dict(

            showgrid=False,

            zeroline=False,

            tickangle=-35
        ),

        yaxis=dict(

            title=y_title,

            showgrid=True,

            gridcolor=GRID_COLOR,

            zeroline=False
        ),

        hovermode="x unified",

        transition={
            "duration": 700,
            "easing": "cubic-in-out"
        }
    )

    return fig


# ============================================================
# CHART 1 — CUSTOMER RATING
# ============================================================

st.markdown(
    """
    <div class="dashboard-card">

    <div class="card-header">

    <div>

    <div class="card-title">
                    Customer Rating
    </div>

    <div class="card-subtitle">
                    Customer satisfaction by customer
    </div>

    </div>

    <div class="card-badge">
                LIVE
    </div>
    </div>
    </div>
    """,
    unsafe_allow_html=True
)


fig_rating = go.Figure()


fig_rating.add_trace(

    go.Scatter(

        x=filtered_data["Customer"],

        y=filtered_data["Customer Rating"],

        mode="lines+markers",

        name="Customer Rating",

        line=dict(
            color=PRIMARY,
            width=3,
            shape="spline"
        ),

        marker=dict(
            size=8
        ),

        hovertemplate=
        "<b>%{x}</b><br>"
        "Rating: %{y:.1f} ⭐"
        "<extra></extra>"
    )
)


fig_rating.update_yaxes(
    range=[3.5, 5.1],
    dtick=0.5
)


fig_rating = apply_chart_layout(
    fig_rating,
    "Rating"
)


st.plotly_chart(
    fig_rating,
    use_container_width=True,
    config=plot_config
)


# ============================================================
# CHART 2 — CUSTOMER REVENUE
# ============================================================

st.markdown(
    """
    <div class="dashboard-card">

    <div class="card-header">

    <div>

    <div class="card-title">
                    Customer Revenue
    </div>

    <div class="card-subtitle">
                    Revenue contribution by customer
    </div>

    </div>

    <div class="card-badge">
                LIVE
    </div>

    </div>

    </div>
    """,
    unsafe_allow_html=True
)


fig_revenue = go.Figure()


fig_revenue.add_trace(

    go.Scatter(

        x=filtered_data["Customer"],

        y=filtered_data["Revenue"],

        mode="lines+markers",

        name="Revenue",

        line=dict(
            color=SECONDARY,
            width=3,
            shape="spline"
        ),

        marker=dict(
            size=8
        ),

        hovertemplate=
        "<b>%{x}</b><br>"
        "Revenue: ₹%{y:,.0f}"
        "<extra></extra>"
    )
)


fig_revenue = apply_chart_layout(
    fig_revenue,
    "Revenue (₹)"
)


st.plotly_chart(
    fig_revenue,
    use_container_width=True,
    config=plot_config
)


# ============================================================
# CHART 3 — CUSTOMER ORDERS
# ============================================================

st.markdown(
    """
    <div class="dashboard-card">

    <div class="card-header">

    <div>

    <div class="card-title">
                    Customer Orders
    </div>

    <div class="card-subtitle">
                    Order volume by customer
    </div>

    </div>

    <div class="card-badge">
                LIVE
    </div>

    </div>

    </div>
    """,
    unsafe_allow_html=True
)


fig_orders = go.Figure()


fig_orders.add_trace(

    go.Scatter(

        x=filtered_data["Customer"],

        y=filtered_data["Orders"],

        mode="lines+markers",

        name="Orders",

        line=dict(
            color=PRIMARY,
            width=3,
            shape="spline"
        ),

        marker=dict(
            size=8
        ),

        hovertemplate=
        "<b>%{x}</b><br>"
        "Orders: %{y:,}"
        "<extra></extra>"
    )
)


fig_orders = apply_chart_layout(
    fig_orders,
    "Orders"
)


st.plotly_chart(
    fig_orders,
    use_container_width=True,
    config=plot_config
)


# ============================================================
# CUSTOMER SUMMARY TABLE
# ============================================================

st.markdown(
    """
    <div class="section-title">
        Customer Summary
    </div>
    """,
    unsafe_allow_html=True
)


display_data = filtered_data.copy()


display_data["Revenue"] = display_data["Revenue"].map(
    lambda x: f"₹{x:,.0f}"
)


display_data["Customer Rating"] = display_data[
    "Customer Rating"
].map(
    lambda x: f"{x:.1f} ⭐"
)


st.dataframe(
    display_data,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="page-footer">

    <span>
            NexaPulse AI
    </span>

    <span>
            Customer Analytics
    </span>

    <span>
            Live Dashboard
    </span>
    </div>
    """,
    unsafe_allow_html=True
)
