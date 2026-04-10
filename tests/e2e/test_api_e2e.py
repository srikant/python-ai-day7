from fastapi.testclient import TestClient
from app.database import get_database
import pytest

def test_get_history_empty(test_app_with_mongo):
    response = test_app_with_mongo.get("/history")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)

def test_analyze_endpoint_positive(test_app_with_mongo):
    payload = {"text": "Hello"}
    response = test_app_with_mongo.post("/analyze", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["sentiment"] == "positive"
    assert data["score"] > 0.5
    assert "timestamp" in data    

def test_full_crud_flow(test_app_with_mongo):
    payload = { "text": "This is terrible"}
    # Analyze
    response = test_app_with_mongo.post("/analyze", json=payload)
    assert response.status_code == 200
    result_id = response.json()["id"]
    

    # Get History
    response = test_app_with_mongo.get("/history")
    assert response.status_code == 200
    history = response.json()
    assert len(history) >= 1
    assert any(h["id"] == result_id for h in history)

    # Delete
    response = test_app_with_mongo.delete(f"/history/{result_id}")
    assert response.status_code == 204

    # Verify Deleted
    response = test_app_with_mongo.get(f"/history")
    remaining = response.json()
    remaining_ids = [j["id"] for j in remaining]
    assert result_id not in remaining_ids