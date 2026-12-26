from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_customer_analytics():
    response = client.get("/analytics/customers")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, dict)

    assert "total_customers" in data
    assert "average_tenure" in data
    assert "average_monthly_charges" in data
    assert "churned_customers" in data
    assert "churn_rate" in data

