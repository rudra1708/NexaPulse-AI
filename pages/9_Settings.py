import streamlit as st

# ============================================================
# NexaPulse AI — Modern Settings
# ============================================================

st.set_page_config(
    page_title="NexaPulse AI | Settings",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# Session State
# -----------------------------
defaults = {
    "settings_theme": "Dark",
    "settings_accent": "Teal",
    "settings_landing": "Executive Overview",
    "settings_density": "Comfortable",
    "settings_refresh": True,
    "settings_refresh_interval": "30 minutes",
    "settings_notifications": True,
    "settings_churn_alerts": True,
    "settings_sales_alerts": True,
    "settings_ai_alerts": True,
    "settings_session_timeout": "30 minutes",
    "settings_2fa": False,
    "settings_ai_provider": "Gemini",
    "settings_ai_model": "Gemini 2.5 Flash",
    "settings_saved": False,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# -----------------------------
# CSS
# -----------------------------
st.markdown(
    """
    <style>
    /* ---------- App ---------- */
    .stApp {
        background:
            radial-gradient(circle at 12% 8%,
                rgba(0,190,200,0.09), transparent 27%),
            radial-gradient(circle at 90% 12%,
                rgba(30,100,255,0.08), transparent 30%),
            #080b12;
        color: #ffffff;
    }

    /* ---------- Sidebar ---------- */
    [data-testid="stSidebar"] {
        background: #09111d;
        border-right: 1px solid #1d3044;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.2rem;
    }

    .sidebar-brand {
        padding: 10px 14px 22px 14px;
        border-bottom: 1px solid #1c2d40;
        margin-bottom: 18px;
    }

    .sidebar-brand-title {
        font-size: 20px;
        font-weight: 800;
        letter-spacing: -0.4px;
    }

    .sidebar-brand-title span {
        color: #00bec8;
    }

    .sidebar-brand-sub {
        margin-top: 4px;
        color: #71869b;
        font-size: 11px;
    }

    .nav-label {
        color: #536b82;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1.2px;
        margin: 20px 14px 8px;
    }

    /* ---------- Main Header ---------- */
    .settings-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        margin: 10px 0 28px;
    }

    .settings-title {
        font-size: 36px;
        line-height: 1.05;
        font-weight: 800;
        letter-spacing: -1.2px;
        color: #ffffff;
    }

    .settings-title span {
        background: linear-gradient(90deg, #00bec8, #4d7cff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .settings-subtitle {
        margin-top: 8px;
        color: #8296aa;
        font-size: 14px;
    }

    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 8px 13px;
        border: 1px solid #21445a;
        border-radius: 999px;
        background: rgba(0,190,200,0.06);
        color: #9db4c8;
        font-size: 12px;
        font-weight: 700;
    }

    .status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #24d38a;
        box-shadow: 0 0 10px rgba(36,211,138,0.75);
    }

    /* ---------- Cards ---------- */
    .section-card {
        background: rgba(13,27,45,0.92);
        border: 1px solid #233850;
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 18px;
        box-shadow: 0 12px 30px rgba(0,0,0,0.12);
        transition: 0.25s ease;
    }

    .section-card:hover {
        border-color: rgba(0,190,200,0.55);
        box-shadow:
            0 12px 30px rgba(0,0,0,0.18),
            0 0 20px rgba(0,190,200,0.05);
    }

    .section-heading {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 18px;
    }

    .section-icon {
        width: 38px;
        height: 38px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 11px;
        background: rgba(0,190,200,0.10);
        border: 1px solid rgba(0,190,200,0.25);
        font-size: 18px;
    }

    .section-name {
        font-size: 17px;
        font-weight: 800;
        color: #ffffff;
    }

    .section-description {
        color: #71869b;
        font-size: 11px;
        margin-top: 3px;
    }

    /* ---------- Quick Cards ---------- */
    .quick-card {
        min-height: 122px;
        background: linear-gradient(
            145deg,
            rgba(16,32,52,0.98),
            rgba(10,23,38,0.98)
        );
        border: 1px solid #233850;
        border-radius: 15px;
        padding: 18px;
        margin-bottom: 18px;
        transition: 0.25s ease;
    }

    .quick-card:hover {
        transform: translateY(-2px);
        border-color: #00aeb8;
        box-shadow: 0 0 22px rgba(0,190,200,0.08);
    }

    .quick-icon {
        font-size: 22px;
        margin-bottom: 10px;
    }

    .quick-title {
        font-size: 14px;
        font-weight: 800;
        color: #ffffff;
    }

    .quick-text {
        margin-top: 5px;
        color: #71869b;
        font-size: 11px;
    }

    .quick-status {
        margin-top: 10px;
        color: #52d6a0;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: .4px;
    }

    /* ---------- Form Controls ---------- */
    div[data-baseweb="select"] > div {
        background: #0b1726;
        border-color: #294057;
        border-radius: 9px;
    }

    div[data-baseweb="select"] > div:hover {
        border-color: #00aeb8;
    }

    [data-testid="stTextInput"] input {
        background: #0b1726;
        border: 1px solid #294057;
        border-radius: 9px;
        color: #ffffff;
    }

    [data-testid="stTextInput"] input:focus {
        border-color: #00bec8;
        box-shadow: 0 0 0 1px rgba(0,190,200,0.18);
    }

    label {
        color: #a9bbcc !important;
        font-size: 12px !important;
        font-weight: 600 !important;
    }

    /* ---------- Toggle ---------- */
    div[data-testid="stCheckbox"] {
        padding: 4px 0;
    }

    /* ---------- Buttons ---------- */
    .stButton > button {
        border-radius: 9px;
        min-height: 40px;
        font-weight: 750;
        transition: .2s ease;
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        border-color: #00bec8;
        box-shadow: 0 0 18px rgba(0,190,200,0.12);
    }

    /* ---------- API Info ---------- */
    .api-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 13px 0;
        border-bottom: 1px solid #1d3044;
    }

    .api-row:last-child {
        border-bottom: none;
    }

    .api-label {
        color: #71869b;
        font-size: 11px;
    }

    .api-value {
        color: #dce8f2;
        font-size: 12px;
        font-weight: 700;
    }

    .connected {
        color: #4fe0a4;
    }

    /* ---------- Footer ---------- */
    .settings-footer {
        text-align: center;
        color: #536b82;
        font-size: 10px;
        padding: 12px 0 4px;
    }

    /* ---------- Streamlit cleanup ---------- */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.markdown(
    """
    <div class="sidebar-brand">
    <div class="sidebar-brand-title">Nexa<span>Pulse</span> AI</div>
    <div class="sidebar-brand-sub">Business Intelligence Platform</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown('<div class="nav-label">GENERAL</div>', unsafe_allow_html=True)
nav_general = st.sidebar.radio(
    "General",
    ["Profile", "Appearance", "Dashboard"],
    label_visibility="collapsed",
)

st.sidebar.markdown('<div class="nav-label">WORKSPACE</div>', unsafe_allow_html=True)
nav_workspace = st.sidebar.radio(
    "Workspace",
    ["Workspace", "Members"],
    label_visibility="collapsed",
)

st.sidebar.markdown('<div class="nav-label">AI & DATA</div>', unsafe_allow_html=True)
nav_ai = st.sidebar.radio(
    "AI & Data",
    ["AI Provider", "API Configuration"],
    label_visibility="collapsed",
)

st.sidebar.markdown('<div class="nav-label">SECURITY</div>', unsafe_allow_html=True)
nav_security = st.sidebar.radio(
    "Security",
    ["Security", "Sessions"],
    label_visibility="collapsed",
)

# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
    <div class="settings-header">
    <div>
    <div class="settings-title">Settings <span>Center</span></div>
    <div class="settings-subtitle">
                Manage your account, workspace, AI configuration and application preferences.
    </div>
    </div>
    <div class="status-pill">
    <span class="status-dot"></span>
            All systems operational
    </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Quick Overview
# -----------------------------
q1, q2, q3, q4 = st.columns(4)

with q1:
    st.markdown(
        """
        <div class="quick-card">
        <div class="quick-icon">👤</div>
        <div class="quick-title">Account</div>
        <div class="quick-text">Profile and identity</div>
        <div class="quick-status">ACTIVE</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with q2:
    st.markdown(
        """
        <div class="quick-card">
        <div class="quick-icon">🎨</div>
        <div class="quick-title">Appearance</div>
        <div class="quick-text">Theme and dashboard UI</div>
        <div class="quick-status">DARK MODE</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with q3:
    st.markdown(
        """
        <div class="quick-card">
        <div class="quick-icon">🤖</div>
        <div class="quick-title">AI Provider</div>
        <div class="quick-text">Generative AI services</div>
        <div class="quick-status">CONNECTED</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with q4:
    st.markdown(
        """
        <div class="quick-card">
        <div class="quick-icon">🔐</div>
        <div class="quick-title">Security</div>
        <div class="quick-text">Access and sessions</div>
        <div class="quick-status">PROTECTED</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# -----------------------------
# Main Settings
# -----------------------------
left, right = st.columns([1.15, 1])

with left:
    # Profile
    st.markdown(
        """
        <div class="section-card">
        <div class="section-heading">
        <div class="section-icon">👤</div>
        <div>
        <div class="section-name">Profile</div>
        <div class="section-description">Your NexaPulse account information</div>
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    p1, p2 = st.columns(2)
    with p1:
        st.text_input("Display Name", value="NexaPulse AI")
    with p2:
        st.text_input("Email", value="user@nexapulse.ai")

    st.text_input("Role", value="Business Intelligence User", disabled=True)

    # Appearance
    st.markdown(
        """
        <div class="section-card">
        <div class="section-heading">
        <div class="section-icon">🎨</div>
        <div>
        <div class="section-name">Appearance</div>
        <div class="section-description">Customize the visual experience</div>
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    a1, a2 = st.columns(2)
    with a1:
        st.selectbox(
            "Theme",
            ["Dark", "Light", "System"],
            key="settings_theme",
        )
    with a2:
        st.selectbox(
            "Accent Color",
            ["Teal", "Blue", "Purple"],
            key="settings_accent",
        )

    # Dashboard
    st.markdown(
        """
        <div class="section-card">
        <div class="section-heading">
        <div class="section-icon">📊</div>
        <div>
        <div class="section-name">Dashboard Preferences</div>
        <div class="section-description">Control how NexaPulse displays analytics</div>
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    d1, d2 = st.columns(2)
    with d1:
        st.selectbox(
            "Default Landing Page",
            [
                "Executive Overview",
                "CRM Management",
                "Sales Analytics",
                "Customer Analytics",
                "AI Insights",
            ],
            key="settings_landing",
        )
    with d2:
        st.selectbox(
            "Dashboard Density",
            ["Comfortable", "Compact", "Spacious"],
            key="settings_density",
        )

    st.checkbox("Enable automatic dashboard refresh", key="settings_refresh")

    if st.session_state.settings_refresh:
        st.selectbox(
            "Refresh Interval",
            ["5 minutes", "15 minutes", "30 minutes", "60 minutes"],
            key="settings_refresh_interval",
        )

    # Notifications
    st.markdown(
        """
        <div class="section-card">
        <div class="section-heading">
        <div class="section-icon">🔔</div>
        <div>
        <div class="section-name">Notifications</div>
        <div class="section-description">Choose which business alerts you receive</div>
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.checkbox("Enable notifications", key="settings_notifications")
    n1, n2, n3 = st.columns(3)

    with n1:
        st.checkbox("Churn alerts", key="settings_churn_alerts")
    with n2:
        st.checkbox("Sales alerts", key="settings_sales_alerts")
    with n3:
        st.checkbox("AI insights", key="settings_ai_alerts")

with right:
    # Workspace
    st.markdown(
        """
        <div class="section-card">
        <div class="section-heading">
        <div class="section-icon">🏢</div>
        <div>
        <div class="section-name">Workspace</div>
        <div class="section-description">Business workspace configuration</div>
        </div>
        </div>
        <div class="api-row">
        <div class="api-label">Workspace</div>
        <div class="api-value">NexaPulse AI</div>
        </div>
        <div class="api-row">
        <div class="api-label">Environment</div>
        <div class="api-value">Development</div>
        </div>
        <div class="api-row">
        <div class="api-label">Database</div>
        <div class="api-value connected">● SQLite Connected</div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # AI Provider
    st.markdown(
        """
        <div class="section-card">
        <div class="section-heading">
        <div class="section-icon">🤖</div>
        <div>
        <div class="section-name">AI Provider</div>
        <div class="section-description">Configure Generative AI for business insights</div>
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.selectbox(
        "Provider",
        ["Gemini", "OpenAI", "Ollama"],
        key="settings_ai_provider",
    )

    st.selectbox(
        "Model",
        [
            "Gemini 2.5 Flash",
            "Gemini 2.5 Pro",
            "GPT-4.1",
            "Local Ollama Model",
        ],
        key="settings_ai_model",
    )

    # API
    st.markdown(
        """
        <div class="section-card">
        <div class="section-heading">
        <div class="section-icon">🔌</div>
        <div>
        <div class="section-name">API Configuration</div>
        <div class="section-description">Backend and service connectivity</div>
        </div>
        </div>
        <div class="api-row">
        <div class="api-label">Backend</div>
        <div class="api-value">127.0.0.1:8000</div>
        </div>
        <div class="api-row">
        <div class="api-label">FastAPI</div>
        <div class="api-value connected">● Connected</div>
        </div>
        <div class="api-row">
        <div class="api-label">Database</div>
        <div class="api-value connected">● Connected</div>
        </div>
        <div class="api-row">
        <div class="api-label">AI Service</div>
        <div class="api-value connected">● Ready</div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Security
    st.markdown(
        """
        <div class="section-card">
        <div class="section-heading">
        <div class="section-icon">🔐</div>
        <div>
        <div class="section-name">Security</div>
        <div class="section-description">Protect account access and sessions</div>
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.checkbox("Two-factor authentication", key="settings_2fa")

    st.selectbox(
        "Session Timeout",
        ["15 minutes", "30 minutes", "1 hour", "4 hours"],
        key="settings_session_timeout",
    )


# -----------------------------
# Platform Services
# -----------------------------
st.markdown("""
<div class="section-card">
<div class="section-heading">
<div class="section-icon">⚙</div>
<div>
<div class="section-name">Platform Services</div><div class="section-description">Monitor and manage NexaPulse AI services</div>
</div>
</div>
</div>
""", unsafe_allow_html=True)

services = [
    ("⚡", "FastAPI Backend", "API, business logic and service endpoints", "ONLINE", "127.0.0.1:8000"),
    ("◉", "SQLite Database", "Customers, sales and review data", "CONNECTED", "nexapulse.db"),
    ("◎", "Machine Learning", "Churn prediction and segmentation", "READY", "Random Forest + K-Means"),
    ("✦", "AI Engine", "Business insights and recommendations", "READY", "Gemini / Local AI"),
    ("▦", "Power BI", "Executive analytics and reporting", "CONNECTED", "NexaPulse_SQLite"),
    ("⌁", "Sales Forecasting", "Revenue and sales trend prediction", "READY", "Forecast Engine"),
    ("◌", "Sentiment Analysis", "Customer review sentiment processing", "READY", "Transformer NLP"),
    ("▤", "Report Generator", "Executive and business report generation", "READY", "Reporting Service"),
    ("◆", "AI Recommendations", "Actionable business recommendations", "READY", "Decision Engine"),
    ("⌖", "Vision / Gesture", "Optional computer-vision interaction", "OPTIONAL", "OpenCV + MediaPipe / YOLO"),
]

status_class = {
    "ONLINE": "connected", "CONNECTED": "connected", "READY": "connected", "OPTIONAL": "",
}

for i in range(0, len(services), 2):
    c1, c2 = st.columns(2)
    for col, item in zip((c1, c2), services[i:i+2]):
        icon, name, desc, status, meta = item
        with col:
            st.markdown(f"""
            <div class="quick-card" style="min-height:145px;">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;">
            <div class="quick-icon">{icon}</div>
            <span class="quick-status {status_class.get(status, '')}">● {status}</span>
            </div>
            <div class="quick-title">{name}</div>
            <div class="quick-text">{desc}</div>
            <div class="api-row" style="margin-top:10px;padding:8px 0 0;">
            <span class="api-label">Configuration</span>
            <span class="api-value">{meta}</span>
            </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(f"Manage {name}", key=f"manage_service_{i}_{name}", use_container_width=True):
                if name == "FastAPI Backend":
                    try:
                        import requests
                        r = requests.get("http://127.0.0.1:8000/health", timeout=3)
                        st.success("FastAPI backend is healthy." if r.status_code == 200 else f"Backend returned HTTP {r.status_code}.")
                    except Exception as e:
                        st.error(f"Backend unavailable: {e}")
                elif name == "SQLite Database":
                    try:
                        import sqlite3
                        db_path = BASE_DIR / "backend" / "nexapulse.db"
                        with sqlite3.connect(db_path) as conn:
                            conn.execute("SELECT 1")
                        st.success("SQLite database connection is working.")
                    except Exception as e:
                        st.error(f"Database check failed: {e}")
                else:
                    st.info(f"{name} is configured as {status}.")

# -----------------------------
# Save Actions
# -----------------------------
st.markdown("<br>", unsafe_allow_html=True)

b1, b2, b3 = st.columns([1, 1, 5])

with b1:
    if st.button("Reset", use_container_width=True):
        for key, value in defaults.items():
            st.session_state[key] = value
        st.rerun()

with b2:
    if st.button("Save Changes", type="primary", use_container_width=True):
        st.session_state.settings_saved = True
        st.success("Settings saved successfully.")

if st.session_state.settings_saved:
    st.caption("Your current preferences are active for this session.")

st.markdown(
    """
    <div class="settings-footer">
        NexaPulse AI • Settings Center • Version 1.0.0
    </div>
    """,
    unsafe_allow_html=True,
)