"""Tests for main API endpoints."""

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_preflight_allows_only_the_local_demo() -> None:
    """Local UI origins can call the API, but remote sites cannot."""
    for origin in ("http://localhost:3000", "http://127.0.0.1:3000"):
        response = client.options(
            "/analyze/",
            headers={"Origin": origin, "Access-Control-Request-Method": "POST"},
        )
        assert response.status_code == 200
        assert response.headers["access-control-allow-origin"] == origin

    response = client.options(
        "/analyze/",
        headers={
            "Origin": "https://exosense.vercel.app",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert response.status_code == 400
    assert "access-control-allow-origin" not in response.headers


def test_health_check() -> None:
    """Test health check endpoint."""
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_root_endpoint() -> None:
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "ExoSense API" in data["message"]
