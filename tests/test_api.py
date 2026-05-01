from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"

def test_topics_search_endpoint():
    response = client.get("/topics/search", params={"q": "python"})
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_chat_endpoint():
    payload = {
        "session_id": "test_session",
        "message": "Explain loops"
    }
    response = client.post("/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "session_id" in data
    assert "response" in data
    assert data["session_id"] == "test_session"