import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="NexaPulse AI | Sales Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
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

    css_path = (Path(__file__).parent.parent/ "css"/ "sales_analytics.css")
    if css_path.exists():
        with open(css_path,"r",encoding="utf-8") as file:
            css = file.read()
        st.markdown(f"<style>{css}</style>",unsafe_allow_html=True)
    else:
        st.warning(f"Sales Analytics CSS not found: {css_path}")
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
        <div class="sidebar-brand-subtitle">AI BUSINESS INTELLIGENCE</div>
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")


    # --------------------------------------------------------
    # NAVIGATION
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
        key="sales_home",
        use_container_width=True
    ):
        st.switch_page("pages/1_Home_Dashboard.py")


    if st.button(
        "👥  CRM Management",
        key="sales_crm",
        use_container_width=True
    ):
        st.switch_page("pages/2_CRM_Management.py")


    if st.button(
        "📊  Sales Analytics",
        key="sales_current",
        use_container_width=True
    ):
        st.rerun()


    if st.button(
        "👤  Customer Analytics",
        key="sales_customer",
        use_container_width=True
    ):
        st.switch_page("pages/4_Customer_Analytics.py")


    if st.button(
        "🤖  AI Insights",
        key="sales_ai",
        use_container_width=True
    ):
        st.switch_page("pages/5_AI_Insights.py")


    if st.button(
        "📈  Reports",
        key="sales_reports",
        use_container_width=True
    ):
        st.switch_page("pages/6_Reports.py")


    if st.button(
        "🖐️  Gesture Control",
        key="sales_gesture",
        use_container_width=True
    ):
        st.switch_page("pages/7_Gesture_Control.py")


    if st.button(
        "💬  AI Assistant",
        key="sales_assistant",
        use_container_width=True
    ):
        st.switch_page("pages/8_AI_Assistant.py")


    if st.button(
        "⚙️  Settings",
        key="sales_settings",
        use_container_width=True
    ):
        st.switch_page("pages/9_Settings.py")


    if st.button(
        "ℹ️  About NexaPulse AI",
        key="sales_about",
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
    <div class="page-label">
                BUSINESS INTELLIGENCE
    </div>
    
    <div class="page-title">
                Sales <span> Analytics </span>
    </div>
    <p>
                Analyze revenue performance, sales trends,
                growth patterns and business forecasts.
    </p>

    </div>
    <div class="header-status">
            <span class="online-dot"></span>
            SALES SYSTEM ACTIVE
    </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DEMO SALES DATA
# ============================================================

sales_data = pd.DataFrame({

    "Month": [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ],

    "Revenue": [
        15.2, 16.8, 18.4, 17.6,
        20.2, 21.5, 23.1, 22.7,
        24.8, 26.4, 28.1, 30.2
    ],

    "Orders": [
        420, 465, 490, 475,
        520, 550, 580, 565,
        610, 650, 690, 735
    ],

    "Forecast": [
        15.8, 17.2, 18.9, 19.1,
        20.9, 22.3, 23.7, 24.6,
        25.8, 27.3, 29.2, 31.6
    ]
})


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_revenue = sales_data["Revenue"].sum()

total_orders = sales_data["Orders"].sum()

latest_revenue = sales_data["Revenue"].iloc[-1]

previous_revenue = sales_data["Revenue"].iloc[-2]

growth = (
    (latest_revenue - previous_revenue)
    / previous_revenue
) * 100

forecast_value = sales_data["Forecast"].iloc[-1]


# ============================================================
# KPI SECTION
# ============================================================

st.markdown(
    """
    <div class="section-heading">
        SALES PERFORMANCE
    </div>
    """,
    unsafe_allow_html=True
)


k1, k2, k3, k4 = st.columns(4)


# ------------------------------------------------------------
# REVENUE
# ------------------------------------------------------------

with k1:

    st.markdown(
        f"""
        <div class="sales-kpi-card">
        <div class="sales-kpi-icon">
                💰
        </div>
        <div class="sales-kpi-title">
                TOTAL REVENUE
        </div>
        <div class="sales-kpi-value">
                ₹{total_revenue:.1f}M
        </div>

        <div class="sales-kpi-change">
                ↑ 8.4% this month
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ------------------------------------------------------------
# GROWTH
# ------------------------------------------------------------

with k2:

    st.markdown(
        f"""
        <div class="sales-kpi-card">
        <div class="sales-kpi-icon"> 📈</div>
        <div class="sales-kpi-title"> SALES GROWTH</div>
        <div class="sales-kpi-value"> {growth:.1f}%</div>
        <div class="sales-kpi-change">   ↑ Positive trend</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ------------------------------------------------------------
# ORDERS
# ------------------------------------------------------------

with k3:

    st.markdown(
        f"""
        <div class="sales-kpi-card">

        <div class="sales-kpi-icon">
                🛒
        </div>
        <div class="sales-kpi-title">
                TOTAL ORDERS
        </div>

        <div class="sales-kpi-value">
                {total_orders:,}
        </div>

        <div class="sales-kpi-change">
                ↑ 7.8% this month
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ------------------------------------------------------------
# FORECAST
# ------------------------------------------------------------

with k4:

    st.markdown(
        f"""
        <div class="sales-kpi-card">

        <div class="sales-kpi-icon">
                🤖
        </div>

        <div class="sales-kpi-title">
                AI FORECAST
        </div>

        <div class="sales-kpi-value">
                ₹{forecast_value:.1f}M
        </div>

        <div class="sales-kpi-change">
                Next month prediction
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# MAIN ANALYTICS
# ============================================================

st.markdown(
    """
    <div class="section-heading">
        REVENUE INTELLIGENCE
    </div>
    """,
    unsafe_allow_html=True
)


left, right = st.columns([1.7, 1])


# ============================================================
# REVENUE TREND
# ============================================================

with left:

    st.markdown(
        """
        <div class="dashboard-card">
        <div class="card-header">
        <div>
        <div class="card-title">
                        Revenue Performance
        </div>

        <div class="card-subtitle">
                        Actual revenue vs AI forecast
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


    fig = go.Figure()


    # Actual revenue

    fig.add_trace(
        go.Scatter(
            x=sales_data["Month"],y=sales_data["Revenue"],mode="lines+markers",name="Actual Revenue",
            line=dict(color="#3b82f6",width=3),
            marker=dict(size=7)
        )
    )


    # AI forecast

    fig.add_trace(
        go.Scatter(
            x=sales_data["Month"],
            y=sales_data["Forecast"],
            mode="lines",
            name="AI Forecast",
            line=dict(
color="#8b5cf6",
                width=2,
                dash="dash"
            )
        )
    )


    fig.update_layout(
        height=370,
        margin=dict(l=10,r=10,t=25,b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#dbe4f0"),
        xaxis=dict(showgrid=False,zeroline=False),
        yaxis=dict(showgrid=True,
            gridcolor="rgba(120,140,170,0.12)",
            zeroline=False,
            tickprefix="₹",
            ticksuffix="M"
        ),
        legend=dict(
            orientation="h",
            y=1.08,
            x=0
        ),
        hovermode="x unified"
    )
    st.plotly_chart(fig,use_container_width=True,config={"displayModeBar": False
    })

with right:
    st.markdown(
        """
        <div class="ai-sales-card">

        <div class="ai-sales-label">
                🤖 AI SALES INTELLIGENCE
        </div>

        <div class="ai-sales-title">
                Revenue growth detected
        </div>

        <div class="ai-sales-description">
                Sales performance is showing a consistent
                upward trend. AI forecasting predicts
                continued growth in the upcoming period.
        </div>

        <div class="ai-factor">

        <span>
                    Growth momentum
        </span>

        <b> +18.6%</b>
        </div>
        <div class="ai-factor">
        <span>Forecast confidence</span>
        <b> 91%</b>
        </div>
        <div class="ai-factor">
        <span>Expected revenue</span>
        <b>
                    ₹31.6M
        </b>
        </div>
        <div class="ai-confidence">

        <div class="confidence-header">
        <span>AI Confidence</span>
        <span>91%</span>
        </div>

        <div class="confidence-bar">
        <div class="confidence-progress"></div>
        </div>

        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# SECONDARY ANALYTICS
# ============================================================

st.markdown(
    """
    <div class="section-heading">
        SALES BREAKDOWN
    </div>
    """,
    unsafe_allow_html=True
)


c1, c2 = st.columns(2)


# ============================================================
# REVENUE BY CHANNEL
# ============================================================

with c1:

    st.markdown(
        """
        <div class="dashboard-card">

        <div class="card-title">
                Revenue by Channel
        </div>

        <div class="card-subtitle">
                Revenue contribution by sales channel
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


    channel_data = pd.DataFrame({

        "Channel": [
            "Online",
            "Retail",
            "Enterprise",
            "Partners",
            "Other"
        ],

        "Revenue": [
            42.1,
            23.7,
            15.8,
            10.4,
            8.0
        ]
    })


    fig_channel = px.bar(
        channel_data,
        x="Revenue",
        y="Channel",
        orientation="h",
        text="Revenue"
    )


    fig_channel.update_traces(
        texttemplate="%{text}%",
        textposition="outside"
    )


    fig_channel.update_layout(

        height=320,

        margin=dict(
            l=10,
            r=45,
            t=15,
            b=10
        ),

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(
            color="#dbe4f0"
        ),

        xaxis=dict(
            showgrid=False,
            ticksuffix="%"
        ),

        yaxis=dict(
            showgrid=False
        )
    )


    st.plotly_chart(
        fig_channel,
        use_container_width=True,
        config={
            "displayModeBar": False
        }
    )


# ============================================================
# MONTHLY ORDERS
# ============================================================

with c2:

    st.markdown(
        """
        <div class="dashboard-card">

        <div class="card-title">
                Monthly Orders
        </div>

        <div class="card-subtitle">
                Order volume throughout the year
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


    fig_orders = go.Figure()


    fig_orders.add_trace(
        go.Bar(
            x=sales_data["Month"],
            y=sales_data["Orders"],
            name="Orders"
        )
    )


    fig_orders.update_layout(

        height=320,

        margin=dict(
            l=10,
            r=10,
            t=15,
            b=10
        ),

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(
            color="#dbe4f0"
        ),

        xaxis=dict(
            showgrid=False
        ),

        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(120,140,170,0.12)"
        ),

        showlegend=False
    )


    st.plotly_chart(
        fig_orders,
        use_container_width=True,
        config={
            "displayModeBar": False
        }
    )


# ============================================================
# EXECUTIVE SALES SUMMARY
# ============================================================

st.markdown(
    """
    <div class="section-heading">
        EXECUTIVE SALES SUMMARY
    </div>
    """,
    unsafe_allow_html=True
)


s1, s2, s3, s4 = st.columns(4)


with s1:

    st.markdown(
        """
        <div class="summary-card">

        <span>
                BEST MONTH
        </span>

        <b>
                December
        </b>

        </div>
        """,
        unsafe_allow_html=True
    )


with s2:

    st.markdown(
        """
        <div class="summary-card">

        <span>
                PEAK REVENUE
        </span>

        <b>
                ₹30.2M
        </b>

        </div>
        """,
        unsafe_allow_html=True
    )


with s3:

    st.markdown(
        """
        <div class="summary-card">

        <span>
                TOP CHANNEL
        </span>

        <b>
                Online
        </b>

        </div>
        """,
        unsafe_allow_html=True
    )


with s4:

    st.markdown(
        """
        <div class="summary-card">

        <span>
                FORECAST CONFIDENCE
        </span>

        <b class="positive">
                91%
        </b>

        </div>
        """,
        unsafe_allow_html=True
    )
# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="page-footer">
    <div>  NexaPulse AI • Sales Intelligence Platform</div>
    <div>     AI-powered revenue analytics and forecasting</div>
    </div>
    """,
    unsafe_allow_html=True
)