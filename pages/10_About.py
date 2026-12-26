import streamlit as st

st.set_page_config(
    page_title="NexaPulse AI | About",
    page_icon="ℹ️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(r'''
<style>
.stApp {
    background:
        radial-gradient(circle at 12% 8%, rgba(0,190,200,.10), transparent 27%),
        radial-gradient(circle at 90% 10%, rgba(30,100,255,.09), transparent 30%),
        #080b12;
    color:#fff;
}
#MainMenu, footer {visibility:hidden;}
header {background:transparent!important;}

[data-testid="stSidebar"] {
    background:#09111d;
    border-right:1px solid #1d3044;
}
[data-testid="stSidebar"] > div:first-child {padding-top:1rem;}

.brand {
    padding:12px 14px 20px;
    border-bottom:1px solid #1c2d40;
    margin-bottom:18px;
}
.brand-title {font-size:20px;font-weight:800;color:#fff;}
.brand-title span {
    background:linear-gradient(90deg,#00bec8,#4d7cff);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}
.brand-sub {margin-top:5px;color:#71869b;font-size:10px;}

.nav-label {
    color:#536b82;
    font-size:9px;
    font-weight:800;
    letter-spacing:1.2px;
    margin:18px 14px 8px;
}

.page-title {
    font-size:38px;
    font-weight:850;
    letter-spacing:-1.5px;
    color:#fff;
}
.page-title span {
    background:linear-gradient(90deg,#00bec8,#4d7cff,#8b6cff);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}
.subtitle {
    max-width:900px;
    margin-top:9px;
    color:#8397aa;
    font-size:14px;
    line-height:1.65;
}

.hero {
    position:relative;
    overflow:hidden;
    padding:34px;
    min-height:250px;
    border:1px solid #29445e;
    border-radius:20px;
    background:linear-gradient(135deg,rgba(15,35,56,.98),rgba(9,20,34,.96));
    box-shadow:0 18px 45px rgba(0,0,0,.22);
}
.hero:after {
    content:"";
    position:absolute;
    width:300px;height:300px;
    right:-100px;top:-140px;
    border-radius:50%;
    border:1px solid rgba(0,190,200,.16);
    box-shadow:0 0 0 28px rgba(0,190,200,.025),0 0 0 58px rgba(0,190,200,.015);
}
.badge {
    display:inline-flex;
    padding:7px 12px;
    border-radius:999px;
    border:1px solid rgba(0,190,200,.3);
    background:rgba(0,190,200,.08);
    color:#5fe0e5;
    font-size:10px;
    font-weight:800;
    letter-spacing:.7px;
}
.hero-title {
    margin-top:17px;
    font-size:29px;
    line-height:1.2;
    font-weight:800;
    max-width:800px;
}
.hero-title span {color:#00bec8;}
.hero-text {
    margin-top:12px;
    max-width:800px;
    color:#8da1b4;
    font-size:13px;
    line-height:1.75;
}
.version {margin-top:20px;color:#5d7489;font-size:10px;font-weight:700;}

.card {
    background:rgba(13,27,45,.92);
    border:1px solid #233850;
    border-radius:16px;
    padding:22px;
    margin-top:18px;
    box-shadow:0 12px 30px rgba(0,0,0,.12);
    transition:.25s ease;
}
.card:hover {
    border-color:rgba(0,190,200,.55);
    box-shadow:0 15px 32px rgba(0,0,0,.18),0 0 22px rgba(0,190,200,.05);
}
.heading {
    display:flex;
    align-items:center;
    gap:12px;
    margin-bottom:16px;
}
.icon {
    width:40px;height:40px;
    display:flex;
    align-items:center;
    justify-content:center;
    border-radius:11px;
    background:rgba(0,190,200,.10);
    border:1px solid rgba(0,190,200,.24);
    font-size:18px;
}
.card-title {color:#fff;font-size:17px;font-weight:800;}
.card-desc {margin-top:3px;color:#71869b;font-size:10px;}
.body {color:#879bad;font-size:12px;line-height:1.75;}

.feature {
    min-height:145px;
    padding:18px;
    background:linear-gradient(145deg,rgba(15,32,51,.98),rgba(9,21,35,.98));
    border:1px solid #233850;
    border-radius:14px;
    margin-top:10px;
}
.feature-icon {font-size:21px;margin-bottom:10px;}
.feature-title {color:#fff;font-size:13px;font-weight:800;}
.feature-text {margin-top:6px;color:#71869b;font-size:10px;line-height:1.6;}

.tech-pill {
    display:inline-block;
    padding:8px 11px;
    margin:4px;
    border-radius:8px;
    background:#0a1726;
    border:1px solid #263d55;
    color:#9fb2c3;
    font-size:10px;
    font-weight:700;
}

.member {
    padding:17px;
    background:#0a1726;
    border:1px solid #233850;
    border-radius:13px;
    margin-top:10px;
}
.role {color:#00bec8;font-size:9px;font-weight:800;letter-spacing:.7px;}
.name {margin-top:7px;color:#fff;font-size:13px;font-weight:800;}
.info {margin-top:4px;color:#71869b;font-size:10px;line-height:1.5;}

.info-row {
    display:flex;
    justify-content:space-between;
    gap:20px;
    padding:14px 0;
    border-bottom:1px solid #1d3044;
}
.info-row:last-child {border-bottom:none;}
.info-label {color:#71869b;font-size:11px;font-weight:700;}
.info-value {color:#dce8f2;font-size:11px;font-weight:700;text-align:right;}

.side-status {
    margin:24px 12px 0;
    padding:14px;
    border:1px solid #233850;
    border-radius:12px;
    background:rgba(13,27,45,.72);
}
.side-status-label {color:#536b82;font-size:9px;font-weight:800;letter-spacing:1px;}
.side-status-value {margin-top:8px;color:#4fe0a4;font-size:11px;font-weight:700;}

.about-footer {
    margin-top:30px;
    padding:20px;
    text-align:center;
    border-top:1px solid #1d3044;
    color:#536b82;
    font-size:10px;
    line-height:1.8;
}
</style>
''', unsafe_allow_html=True)

st.sidebar.markdown('''
<div class="brand">
    <div class="brand-title">Nexa<span>Pulse</span> AI</div>
    <div class="brand-sub">Business Intelligence Platform</div>
</div>
<div class="nav-label">ABOUT</div>
''', unsafe_allow_html=True)

section = st.sidebar.radio(
    "About Navigation",
    ["Overview", "Capabilities", "Technology", "Team", "Project Information"],
    label_visibility="collapsed",
)

st.sidebar.markdown('''
<div class="side-status">
    <div class="side-status-label">PLATFORM STATUS</div>
    <div class="side-status-value">● SYSTEM ONLINE</div>
    <div style="margin-top:5px;color:#71869b;font-size:10px;">NexaPulse AI v1.0.0</div>
</div>
''', unsafe_allow_html=True)

st.markdown('''
<div style="margin:12px 0 30px;">
    <div class="page-title">About <span>NexaPulse AI</span></div>
    <div class="subtitle">
        Intelligent Business Intelligence & Customer Decision Platform
        designed to transform business data into actionable insights,
        predictions and AI-assisted decisions.
    </div>
</div>
''', unsafe_allow_html=True)

if section == "Overview":
    st.markdown('''
    <div class="hero">
        <div class="badge">INTELLIGENT BUSINESS ANALYTICS PLATFORM</div>
        <div class="hero-title">
            Transforming <span>Business Data</span> into Intelligent Decisions
        </div>
        <div class="hero-text">
            NexaPulse AI brings CRM data, sales analytics, customer intelligence,
            machine learning, business dashboards and Generative AI together in
            one unified platform. It helps organizations understand customers,
            monitor performance, predict risks and generate decision-ready insights.
        </div>
        <div class="version">TEAM NEXAPULSE AI • ACADEMIC SESSION 2026–27</div>
    </div>

    <div class="card">
        <div class="heading">
            <div class="icon">🎯</div>
            <div>
                <div class="card-title">Our Objective</div>
                <div class="card-desc">From raw data to business action</div>
            </div>
        </div>
        <div class="body">
            NexaPulse AI reduces the gap between raw operational data and
            business decision-making by combining data engineering, analytics,
            machine learning, visualization and Generative AI into one workflow.
        </div>
    </div>
    ''', unsafe_allow_html=True)

    cols = st.columns(4)
    features = [
        ("📊","Business Intelligence","Executive dashboards, KPIs and interactive analytics."),
        ("👥","Customer Intelligence","Customer 360°, segmentation and churn insights."),
        ("🤖","AI Intelligence","AI-assisted summaries, recommendations and insights."),
        ("🔮","Predictive Analytics","Machine learning for churn and sales forecasting."),
    ]
    for col, (icon, title, text) in zip(cols, features):
        with col:
            st.markdown(
                f'<div class="feature"><div class="feature-icon">{icon}</div>'
                f'<div class="feature-title">{title}</div>'
                f'<div class="feature-text">{text}</div></div>',
                unsafe_allow_html=True,
            )

elif section == "Capabilities":
    st.markdown('''
    <div class="card">
        <div class="heading">
            <div class="icon">🚀</div>
            <div>
                <div class="card-title">Platform Capabilities</div>
                <div class="card-desc">Core modules included in NexaPulse AI</div>
            </div>
        </div>
    </div>
    ''', unsafe_allow_html=True)

    capabilities = [
        ("👤","Customer 360°","Centralized customer intelligence and profile analysis."),
        ("📈","Sales Analytics","Revenue, orders, product and sales performance analysis."),
        ("⚠️","Churn Prediction","Machine learning identifies elevated customer churn risk."),
        ("🧩","Customer Segmentation","Clustering groups customers into meaningful segments."),
        ("💬","Sentiment Analysis","NLP helps understand customer feedback and reviews."),
        ("🤖","AI Business Assistant","Generative AI answers business questions using analytics context."),
        ("📄","AI Report Generation","Generate structured business summaries and reports."),
        ("🖐️","Gesture Control","Computer vision provides a touchless dashboard interaction layer."),
    ]

    for i in range(0, len(capabilities), 4):
        cols = st.columns(4)
        for col, item in zip(cols, capabilities[i:i+4]):
            icon, title, text = item
            with col:
                st.markdown(
                    f'<div class="feature"><div class="feature-icon">{icon}</div>'
                    f'<div class="feature-title">{title}</div>'
                    f'<div class="feature-text">{text}</div></div>',
                    unsafe_allow_html=True,
                )

elif section == "Technology":
    st.markdown('''
    <div class="card">
        <div class="heading">
            <div class="icon">🛠️</div>
            <div>
                <div class="card-title">Technology Stack</div>
                <div class="card-desc">Technologies used across the platform</div>
            </div>
        </div>
        <div class="body">
            NexaPulse AI combines Python analytics, relational data storage,
            machine learning, business intelligence, natural language
            processing, computer vision and Generative AI.
        </div>
    </div>
    ''', unsafe_allow_html=True)

    groups = {
        "Programming & Data":["Python","Pandas","NumPy","SQL","SQLAlchemy"],
        "Analytics & BI":["Streamlit","Power BI","Plotly","Matplotlib","Seaborn"],
        "Machine Learning":["Scikit-learn","Random Forest","K-Means","Predictive Analytics"],
        "NLP & Generative AI":["Transformers","Hugging Face","Gemini","OpenAI","Ollama"],
        "Computer Vision":["OpenCV","MediaPipe","YOLO Pose","Gesture Recognition"],
        "Backend & Database":["FastAPI","SQLite","PostgreSQL","REST API"],
        "Development":["Visual Studio Code","Git","GitHub","Python Virtual Environment"],
    }

    for title, technologies in groups.items():
        pills = "".join(f'<span class="tech-pill">{x}</span>' for x in technologies)
        st.markdown(
            f'<div class="card"><div class="card-title">{title}</div>'
            f'<div style="margin-top:10px;">{pills}</div></div>',
            unsafe_allow_html=True,
        )

elif section == "Team":
    st.markdown('''
    <div class="card">
        <div class="heading">
            <div class="icon">👨‍💻</div>
            <div>
                <div class="card-title">NexaPulse AI Team</div>
                <div class="card-desc">B.Tech mini project development team</div>
            </div>
        </div>
        <div class="body">
            Computer Science & Engineering (Artificial Intelligence & Machine Learning)
        </div>
    </div>
    ''', unsafe_allow_html=True)

    team = [
        ("TEAM LEADER","Rudra Awasthi","Lead Architect & Project Head","Frontend Developer & Power BI Analyst"),
        ("TEAM MEMBER","Mohd Anas","AI & Data Developer","Data Scientist"),
        ("TEAM MEMBER","Ravi Kumar","Backend Developer","Database Administrator"),
        ("TEAM MEMBER","Nagesh","Frontend & UI/UX Developer","ML & Analytics Specialist"),
    ]

    cols = st.columns(4)
    for col, (role, name, roll, branch) in zip(cols, team):
        with col:
            st.markdown(
                f'<div class="member"><div class="role">{role}</div>'
                f'<div class="name">{name}</div>'
                f'<div class="info">{roll}<br>{branch}</div></div>',
                unsafe_allow_html=True,
            )

elif section == "Project Information":
    st.markdown('''
    <div class="card">
        <div class="heading">
            <div class="icon">📋</div>
            <div>
                <div class="card-title">Project Information</div>
                <div class="card-desc">Academic and platform information</div>
            </div>
        </div>
    </div>
    ''', unsafe_allow_html=True)

    info = [
        ("Project","NexaPulse AI"),
        ("Full Title","Intelligent Business Intelligence & Customer Decision Platform"),
        ("Tagline","Transforming Business Data into Intelligent Decisions"),
        ("Team","NexaPulse AI"),
        ("Department","Computer Science & Engineering (Artificial Intelligence & Machine Learning)"),
        ("Academic Session","2026–27"),
        ("Platform","Streamlit + FastAPI"),
        ("Database","SQLite / PostgreSQL compatible"),
        ("AI Layer","Machine Learning + Transformers + Generative AI"),
    ]

    for label, value in info:
        st.markdown(
            f'<div class="card" style="padding:14px 20px;margin-top:9px;'
            f'display:flex;justify-content:space-between;align-items:center;">'
            f'<div class="info-label">{label}</div>'
            f'<div class="info-value">{value}</div></div>',
            unsafe_allow_html=True,
        )

st.markdown('''
<div class="about-footer">
    <strong>NexaPulse AI</strong><br>
    Intelligent Business Intelligence & Customer Decision Platform<br>
    Version 1.0.0 • Academic Session 2026–27
</div>
''', unsafe_allow_html=True)
