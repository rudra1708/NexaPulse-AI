from fastapi.testclient import TestClient
from backend.main import app
client = TestClient(app)
def test_churn_prediction():
    customer_id = "7590-VHVEG"
    response = client.get(
        f"/ml/churn/{customer_id}"
    )
    assert response.status_code == 200
    data = response.json()
    assert "customer_id" in data
    assert "prediction" in data
    assert "churn_probability" in data
    assert "risk_level" in data
def test_churn_probability():
    customer_id = "7590-VHVEG"
    response = client.get(
        f"/ml/churn/{customer_id}"
    )
    assert response.status_code == 200
    data = response.json()
    probability = data["churn_probability"]
    assert 0 <= probability <= 1
def test_churn_risk_level():
    customer_id = "7590-VHVEG"

    response = client.get(
        f"/ml/churn/{customer_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["risk_level"] in [
        "Low",
        "Medium",
        "High"
    ]
def test_invalid_customer():
    response = client.get(
        "/ml/churn/INVALID_CUSTOMER_ID"
    )
    assert response.status_code in [400, 404]