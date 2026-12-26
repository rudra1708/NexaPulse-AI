from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_get_customers():
    response = client.get("/customers/")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0


def test_get_customer_by_id():
    customer_id = "7590-VHVEG"

    response = client.get(
        f"/customers/{customer_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["customerID"] == customer_id


def test_get_invalid_customer():
    response = client.get(
        "/customers/INVALID_CUSTOMER_ID"
    )

    assert response.status_code == 404


def test_customer_response_is_json():
    response = client.get("/customers/")

    assert response.status_code == 200

    assert response.headers[
        "content-type"
    ].startswith("application/json")