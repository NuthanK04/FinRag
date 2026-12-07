import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_agent_health():
    response = client.get("/api/v1/agent/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ready"
    assert response.json()["workflow"] == "LangGraph"


def test_agent_capabilities():
    response = client.get("/api/v1/agent/capabilities")
    assert response.status_code == 200

    data = response.json()
    assert set(data["agents"]) == {"financial", "research", "risk"}
    assert len(data["capabilities"]) >= 8
    assert len(data["companies"]) == 5


def test_agent_model_configuration():
    response = client.get("/api/v1/agent/capabilities")
    models = response.json()["models"]

    assert models["llm"]
    assert models["embedding"]


@pytest.mark.parametrize("question", [
    "",
    "a",
    "ab",
    "x" * 4001,
])
def test_invalid_question_length(question):
    response = client.post(
        "/api/v1/agent/ask",
        json={"question": question},
    )

    assert response.status_code == 422


def test_missing_question():
    response = client.post("/api/v1/agent/ask", json={})
    assert response.status_code == 422


def test_invalid_question_type():
    response = client.post(
        "/api/v1/agent/ask",
        json={"question": ["invalid"]},
    )

    assert response.status_code == 422
