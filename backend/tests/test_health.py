from pathlib import Path
from typing import Annotated

import pytest
from app.core.config import Settings
from app.core.database import build_engine_kwargs, get_db_session
from app.main import create_app
from fastapi import Depends
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlalchemy.orm import Session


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
    with TestClient(app) as client:
        response = client.get("/health/ready")

        assert response.status_code == 200
        assert response.json() == {"status": "ready", "checks": {"database": "not_configured"}}
        assert app.state.db_engine is None


def test_health_ready_placeholder_database_treated_as_not_configured() -> None:
    app = create_app(
        Settings(
            app_env="test",
            database_url="postgresql://<db_user>:<db_password>@<host>:5432/postgres",
        )
    )
    with TestClient(app) as client:
        response = client.get("/health/ready")

        assert response.status_code == 200
        assert response.json() == {"status": "ready", "checks": {"database": "not_configured"}}
        assert app.state.db_engine is None


def test_health_ready_reachable_database_and_reuses_shared_engine(tmp_path: Path) -> None:
    db_file = tmp_path / "ready_check.db"
    app = create_app(
        Settings(
            app_env="test",
            database_url=f"sqlite:///{db_file.as_posix()}",
        )
    )
    with TestClient(app) as client:
        initial_engine = app.state.db_engine
        assert initial_engine is not None

        for _ in range(3):
            response = client.get("/health/ready")
            assert response.status_code == 200
            assert response.json() == {"status": "ready", "checks": {"database": "ok"}}
            assert app.state.db_engine is initial_engine


def test_app_lifespan_disposes_engine_on_shutdown(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    db_file = tmp_path / "lifecycle.db"
    app = create_app(
        Settings(
            app_env="test",
            database_url=f"sqlite:///{db_file.as_posix()}",
        )
    )
    dispose_calls = 0

    with TestClient(app) as client:
        engine = app.state.db_engine
        assert engine is not None
        assert app.state.db_sessionmaker is not None

        original_dispose = engine.dispose

        def tracked_dispose() -> None:
            nonlocal dispose_calls
            dispose_calls += 1
            original_dispose()

        monkeypatch.setattr(engine, "dispose", tracked_dispose)
        resp = client.get("/health/ready")
        assert resp.status_code == 200

    assert dispose_calls == 1
    assert app.state.db_engine is None
    assert app.state.db_sessionmaker is None


def test_health_ready_unreachable_database_returns_503() -> None:
    app = create_app(
        Settings(
            app_env="test",
            database_url="postgresql+psycopg://invalid:invalid@127.0.0.1:1/nonexistent",
            db_connect_timeout=5,
        )
    )
    with TestClient(app) as client:
        response = client.get("/health/ready")

        assert response.status_code == 503
        assert response.json() == {"status": "not_ready", "checks": {"database": "unreachable"}}


def test_postgres_engine_uses_configurable_timeout_and_pooling() -> None:
    default_settings = Settings(app_env="test", database_url=None)
    assert default_settings.db_connect_timeout == 10

    custom_settings = Settings(
        app_env="test",
        database_url=None,
        db_connect_timeout=15,
        db_pool_size=7,
        db_max_overflow=3,
        db_pool_recycle=900,
    )
    kwargs = build_engine_kwargs(
        custom_settings,
        "postgresql+psycopg://user:pw@localhost:5432/postgres",
    )

    assert kwargs["pool_pre_ping"] is True
    assert kwargs["connect_args"] == {"connect_timeout": 15}
    assert kwargs["pool_size"] == 7
    assert kwargs["max_overflow"] == 3
    assert kwargs["pool_recycle"] == 900


def test_get_db_session_yields_and_closes_managed_session(tmp_path: Path) -> None:
    db_file = tmp_path / "session_check.db"
    app = create_app(
        Settings(
            app_env="test",
            database_url=f"sqlite:///{db_file.as_posix()}",
        )
    )

    @app.get("/_test/db-ping")
    def db_ping(db: Annotated[Session, Depends(get_db_session)]) -> dict[str, int]:
        value = int(db.execute(text("SELECT 1")).scalar_one())
        return {"value": value}

    with TestClient(app) as client:
        resp = client.get("/_test/db-ping")
        assert resp.status_code == 200
        assert resp.json() == {"value": 1}


def test_cors_allows_exact_frontend_origin_and_blocks_others() -> None:
    app = create_app(Settings(app_env="test", frontend_url="http://localhost:3000"))
    client = TestClient(app)

    allowed = client.get("/health/live", headers={"Origin": "http://localhost:3000"})
    assert allowed.headers.get("access-control-allow-origin") == "http://localhost:3000"

    blocked = client.get("/health/live", headers={"Origin": "https://evil.example.com"})
    assert blocked.headers.get("access-control-allow-origin") is None
