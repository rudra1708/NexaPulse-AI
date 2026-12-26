import sqlite3
from fastapi.testclient import TestClient
from backend.main import app
client = TestClient(app)
def get_test_tweet_id():
    connection = sqlite3.connect(
        "backend/nexapulse.db"
    )
    result = connection.execute(
        """
        SELECT tweet_id
        FROM reviews
        WHERE text IS NOT NULL
        AND TRIM(text) != ''
        LIMIT 1
        """
    ).fetchone()
    connection.close()
    return result[0]
def test_sentiment_analysis():
    tweet_id = get_test_tweet_id()
    response = client.get(
        f"/ml/sentiment/{tweet_id}"
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert data["tweet_id"] == tweet_id
    assert "text" in data
    assert "sentiment" in data
    assert data["sentiment"] in [
        "Positive",
        "Negative",
        "Neutral"
    ]
def test_invalid_sentiment_tweet():

    response = client.get(
        "/ml/sentiment/999999999999999999"
    )

    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Review not found"