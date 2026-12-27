# 🚀 NexaPulse AI

### AI-Powered Business Intelligence & Customer Decision Platform

---

## 📌 Overview

**NexaPulse AI** is an AI-powered business intelligence and customer decision platform designed to convert raw business data into meaningful insights and actionable recommendations.

The platform integrates data analytics, predictive machine learning models, interactive dashboards, and AI-driven decision support into a unified system.

It enables businesses to:

- Understand customer behavior and purchasing patterns.
- Monitor sales performance and business KPIs.
- Identify customer segments using machine learning.
- Forecast future sales trends.
- Analyze customer sentiment.
- Generate intelligent business recommendations.
- Simulate business decisions before implementation.
- Create dynamic dashboards using AI-powered capabilities.

## 🎯 Problem Statement

Businesses generate large amounts of customer, sales, and operational data. However, extracting meaningful insights and converting them into practical business decisions remains challenging.

Traditional business intelligence systems primarily focus on historical reporting and visualization, with limited predictive and intelligent decision-making capabilities.

NexaPulse AI addresses this challenge by combining:

- Business Intelligence for performance monitoring.
- Machine Learning for prediction and customer analytics.
- Generative AI for intelligent recommendations and decision support.
- REST APIs for modular and scalable integration.

## ✨ Key Features

| Feature                        | Description                                                            |
| ------------------------------ | ---------------------------------------------------------------------- |
| 📊 Interactive BI Dashboard    | Visualize business performance through interactive charts and reports. |
| 💰 Sales Analytics             | Analyze revenue, sales trends, and product performance.                |
| 👥 Customer Analytics          | Understand customer behavior and purchasing patterns.                  |
| 🎯 Customer Segmentation       | Group customers using machine learning algorithms.                     |
| 📈 Sales Forecasting           | Predict future sales using predictive ML models.                       |
| 💬 Sentiment Analysis          | Analyze customer feedback and opinions.                                |
| 🤖 AI Business Recommendations | Generate intelligent, data-driven business suggestions.                |
| 🧠 AI Dashboard Generation     | Support dynamic dashboard generation through AI.                       |
| 🔮 AI Decision Simulation      | Explore potential business outcomes before making decisions.           |
| 📡 ML Model Monitoring         | Monitor machine learning model performance.                            |
| 🔐 Google OAuth                | Provide Google authentication endpoints.                               |
| 🔗 REST API Integration        | Enable communication between frontend and backend services.            |

## 🛠️ Technology Stack

| Category           | Technologies         |
| ------------------ | -------------------- |
| Frontend           | Python, Streamlit    |
| Backend            | FastAPI              |
| Database           | SQLite               |
| ORM                | SQLAlchemy           |
| Data Processing    | Pandas, NumPy        |
| Machine Learning   | Scikit-learn         |
| Data Visualization | Plotly               |
| Authentication     | Google OAuth         |
| API Architecture   | REST API             |
| Development Tools  | VS Code, Git, GitHub |

## 🏗️ System Architecture

NexaPulse AI follows a modular architecture that separates the user interface, backend services, database, analytics, machine learning, and AI capabilities.

```text
                 ┌─────────────────────────┐
                 │       USER              │
                 └────────────┬────────────┘
                              │
                 ┌────────────▼────────────┐
                 │   STREAMLIT FRONTEND    │
                 │  Interactive Dashboard  │
                 └────────────┬────────────┘
                              │
                        REST API
                              │
                 ┌────────────▼────────────┐
                 │      FASTAPI BACKEND    │
                 │                         │
                 │  Authentication         │
                 │  Business Logic         │
                 │  API Routers            │
                 └──────┬──────────┬───────┘
                        │          │
              ┌─────────▼───┐  ┌───▼──────────┐
              │  DATABASE   │  │ ANALYTICS &  │
              │  SQLite     │  │ ML SERVICES  │
              │ SQLAlchemy  │  │              │
              └─────────────┘  └──────┬───────┘
                                      │
                           ┌───────── ▼────────┐
                           │   AI SERVICES     │
                           │ Recommendations   │
                           │ Decision Support  │
                           │ AI Dashboards     │
                           └────────────────── ┘
```

## 📂 Project Structure

```text
NexaPulse-AI/
│
├── app.py
│
├── pages/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   │
│   ├── routers/
│   ├── analytics/
│   ├── ml/
│   ├── ml_models/
│   ├── services/
│   └── tests/
│
├── ai/
│
├── assets/
├── css/
├── data/
├── reports/
├── utils/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

Follow these steps to run NexaPulse AI locally.

### 1. Clone the Repository

```bash
git clone https://github.com/rudra1708/NexaPulse-AI.git
```

```bash
cd NexaPulse-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

Add the required configuration values using your own credentials.

Example:

```env
DATABASE_URL=sqlite:///./nexapulse.db

GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret

SECRET_KEY=your_secret_key
```

**Security Note:** Never commit API keys, OAuth secrets, passwords, or `.env` files to GitHub.

### 5. Start the Backend Server

```bash
python -m uvicorn backend.main:app --reload --port 8000
```

Backend URL:

[http://127.0.0.1:8000](http://127.0.0.1:8000)

API Documentation:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 6. Start the Frontend

Open another terminal and run:

```bash
streamlit run app.py
```

Frontend URL:

[http://localhost:8501](http://localhost:8501)

## 📊 Core Modules

### 1. Business Intelligence Module

- Business KPI monitoring.
- Sales performance analysis.
- Customer analytics.
- Interactive data visualization.

### 2. Machine Learning Module

- Customer segmentation.
- Sales forecasting.
- Sentiment analysis.
- Predictive analytics.

### 3. AI Intelligence Module

- AI-powered business recommendations.
- AI dashboard generation.
- Business decision simulation.
- Intelligent decision support.

### 4. Backend & Database Module

- FastAPI REST endpoints.
- SQLAlchemy database operations.
- SQLite data storage.
- Authentication integration.

## 🔮 Future Enhancements

The platform can be extended with:

- Autonomous AI business agents.
- Advanced RAG-based business intelligence.
- Real-time analytics and monitoring.
- Automated business report generation.
- Advanced anomaly detection.
- Customer churn prediction.
- What-if business scenario analysis.
- Multi-tenant cloud deployment.
- Integration with external business data sources.

## 👨‍💻 Project Team & Contributions

NexaPulse AI was developed collaboratively, with team members contributing to different technical and functional modules.

| Team Member       | Role                              | Responsibilities                                                                                                                             |  
| ----------------- | --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | 
| **Rudra Awasthi** | **Team Leader & AI/ML Developer** | Project planning, system architecture, team coordination, AI/ML integration, business analytics, implementation, testing, and documentation. |   
| Mohd Anas         | AI & Data Developer               | AI integration, data processing, machine learning development, and data science.                                                             |   
| Ravi Kumar        | Backend Developer                 | Backend engineering, API development, database design, and database administration.                                                          |   
| Nagesh            | Frontend & UI/UX Developer        | Frontend development, user interface design, user experience, ML integration, and analytics.                                                 |   

### 👨‍💼 Team Leadership – Rudra Awasthi

As the team leader, Rudra was responsible for coordinating project development and contributing to the overall technical direction of NexaPulse AI.

Key responsibilities:

- Project planning and task distribution.
- System architecture and technology selection.
- Coordination of frontend and backend development.
- Integration of BI and ML components.
- AI feature development and integration.
- Code integration, testing, and debugging.
- Technical documentation and project progress monitoring.

## 🎓 Academic Information

**Project Name:** NexaPulse AI

**Project Domain:** Artificial Intelligence, Machine Learning & Business Intelligence

**Degree:** B.Tech – Computer Science and Artificial Intelligence

**Project Category:** Academic / Team Project

## 👤 Author

**Rudra Awasthi**

B.Tech – Computer Science and Artificial Intelligence

GitHub: [@rudra1708](https://github.com/rudra1708)

Project Repository: [NexaPulse-AI](https://github.com/rudra1708/NexaPulse-AI)

---

## ⭐ Support

If you find NexaPulse AI interesting, consider giving this repository a ⭐ on GitHub.

Your support and feedback are appreciated!
