from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.config import settings
from app.middleware.security import SecurityMiddleware


def create_client(monkeypatch):
    monkeypatch.setattr(settings, "FINRAG_REQUIRE_API_KEY", True)
    monkeypatch.setattr(settings, "FINRAG_API_KEY", "test-security-key")

    app = FastAPI()
    app.add_middleware(SecurityMiddleware)

    @app.get("/health")
    def health():
        return {"status": "healthy"}

    @app.get("/api/protected")
    def protected():
        return {"status": "authorized"}

    @app.post("/api/protected")
    def protected_post():
        return {"status": "authorized"}

    return TestClient(app)


def test_public_health(monkeypatch):
    client = create_client(monkeypatch)
    assert client.get("/health").status_code == 200


def test_missing_api_key(monkeypatch):
    client = create_client(monkeypatch)
    assert client.get("/api/protected").status_code == 401


def test_invalid_api_key(monkeypatch):
    client = create_client(monkeypatch)
    response = client.get(
        "/api/protected",
        headers={"X-FinRAG-API-Key": "invalid-key"}
    )
    assert response.status_code == 401


def test_valid_api_key(monkeypatch):
    client = create_client(monkeypatch)
    response = client.get(
        "/api/protected",
        headers={"X-FinRAG-API-Key": "test-security-key"}
    )
    assert response.status_code == 200


def test_security_headers(monkeypatch):
    client = create_client(monkeypatch)
    response = client.get("/health")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "SAMEORIGIN"
    assert "X-Request-ID" in response.headers


def test_oversized_request(monkeypatch):
    client = create_client(monkeypatch)
    response = client.post(
        "/api/protected",
        headers={"X-FinRAG-API-Key": "test-security-key"},
        json={"question": "a" * 70000}
    )
    assert response.status_code == 413


def test_missing_server_key(monkeypatch):
    client = create_client(monkeypatch)
    monkeypatch.setattr(settings, "FINRAG_API_KEY", "")
    assert client.get("/api/protected").status_code == 503
