from pathlib import Path

from app.core.config import Settings
from app.main import create_app
from fastapi.testclient import TestClient


def test_health_live_returns_ok_and_security_headers() -> None:
    app = create_app(Settings(app_env="test", frontend_url="http://localhost:3000"))
    client = TestClient(app)

    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["X-Request-ID"].startswith("req_")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["Referrer-Policy"] == "strict-origin-when-cross-origin"


def test_health_live_preserves_valid_incoming_request_id() -> None:
    app = create_app(Settings(app_env="test"))
    client = TestClient(app)

    response = client.get("/health/live", headers={"X-Request-ID": "req_trace_12345"})

    assert response.status_code == 200
    assert response.headers["X-Request-ID"] == "req_trace_12345"


def test_health_ready_unconfigured_database() -> None:
    app = create_app(Settings(app_env="test", database_url=None))
    client = TestClient(app)

    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready", "checks": {"database": "not_configured"}}


def test_health_ready_reachable_database(tmp_path: Path) -> None:
    db_file = tmp_path / "ready_check.db"
    app = create_app(
        Settings(
            app_env="test",
            database_url=f"sqlite:///{db_file.as_posix()}",
        )
    )
    client = TestClient(app)

    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready", "checks": {"database": "ok"}}


def test_health_ready_unreachable_database_returns_503() -> None:
    app = create_app(
        Settings(
            app_env="test",
            database_url="postgresql+psycopg://invalid:invalid@127.0.0.1:1/nonexistent",
        )
    )
    client = TestClient(app)

    response = client.get("/health/ready")

    assert response.status_code == 503
    assert response.json() == {"status": "not_ready", "checks": {"database": "unreachable"}}


def test_cors_allows_exact_frontend_origin_and_blocks_others() -> None:
    app = create_app(Settings(app_env="test", frontend_url="http://localhost:3000"))
    client = TestClient(app)

    allowed = client.get("/health/live", headers={"Origin": "http://localhost:3000"})
    assert allowed.headers.get("access-control-allow-origin") == "http://localhost:3000"

    blocked = client.get("/health/live", headers={"Origin": "https://evil.example.com"})
    assert blocked.headers.get("access-control-allow-origin") is None
