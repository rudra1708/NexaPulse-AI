from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_customer_kpis():
    response = client.get("/kpi/customers")

    assert response.status_code == 200

    data = response.json()

    assert "total_customers" in data
    assert "average_tenure" in data
    assert "churned_customers" in data
    assert "churn_rate" in data

    assert data["total_customers"] == 7043
    assert data["churned_customers"] == 1869