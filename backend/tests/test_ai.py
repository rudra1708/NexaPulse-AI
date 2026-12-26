from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_ai_insight():

    response = client.post(
        "/ai/insight",
        json={
            "question": "How can we reduce customer churn?",
            "business_data": {
                "total_customers": 7043,
                "churned_customers": 1869,
                "churn_rate": 26.54
            }
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)


def test_ai_missing_question():
    response = client.post(
        "/ai/insight",
        json={
            "business_data": {
                "total_customers": 7043
            }
        }
    )
    assert response.status_code == 422


def test_ai_missing_business_data():
    response = client.post(
        "/ai/insight",
        json={
            "question": "How can we reduce customer churn?"
        }
    )
    assert response.status_code == 422