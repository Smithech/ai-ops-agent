from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_chat_endpoint():

    response = client.post(
        "/chat",
        json={
            "session_id": "test-session",
            "message": "Show today's incidents",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["success"] is True
    assert "answer" in data