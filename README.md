# NexaPulse AI
### AI-Powered Business Intelligence & Customer Decision Platform

NexaPulse AI is an intelligent business analytics platform combining Business Intelligence, Machine Learning, and Generative AI to help businesses understand customers, analyze performance, and make data-driven decisions.

## Key Features

- Interactive business intelligence dashboard.
- Sales and customer analytics.
- KPI monitoring and reporting.
- Customer segmentation.
- Sales forecasting.
- Sentiment analysis.
- AI-powered business recommendations.
- AI dashboard generation.
- AI decision simulation.
- ML model monitoring.
- Google OAuth authentication endpoints.
- REST API integration.

## Technology Stack

| Category | Technology |
|---|---|
| Frontend | Python, Streamlit |
| Backend | FastAPI |
| Database | SQLite, SQLAlchemy |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Visualization | Plotly |
| Authentication | Google OAuth |
| API | REST API |

## Project Structure

```text
NexaPulse-AI/
│
├── app.py
├── pages/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── routers/
│   ├── analytics/
│   ├── ml/
│   ├── ml_models/
│   ├── services/
│   └── tests/
│
├── ai/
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

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/rudra1708/NexaPulse-AI.git
cd NexaPulse-AI
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

Add the environment variables required by the application using your own credentials.

Never upload API keys, OAuth secrets, or `.env` files to GitHub.

### 5. Start Backend

```bash
python -m uvicorn backend.main:app --reload --port 8000
```

Backend:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 6. Start Frontend

Open another terminal:

```bash
streamlit run app.py
```

Frontend:

http://localhost:8501

## Database

NexaPulse AI uses SQLite and SQLAlchemy for database operations and data management.

## Future Enhancements

- Advanced predictive analytics.
- Intelligent AI business agents.
- Real-time business monitoring.
- Automated business reporting.
- Advanced anomaly detection.
- Improved customer behavior prediction.

## Author

**Rudra Awasthi**

B.Tech – Computer Science and Artificial Intelligence

GitHub: https://github.com/rudra1708

---

*Transforming business data into actionable intelligence.*
