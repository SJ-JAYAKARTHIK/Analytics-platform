import json
import logging

from app.core.config import Settings
from app.core.exceptions import AppError
from app.core.logging import JsonFormatter, redact_string, redact_value, set_request_id
from app.main import create_app
from fastapi.testclient import TestClient


def test_404_returns_standard_error_envelope() -> None:
    app = create_app(Settings(app_env="test"))
    client = TestClient(app)

    response = client.get("/does-not-exist", headers={"X-Request-ID": "req_missing_01"})

    assert response.status_code == 404
    body = response.json()
    assert body == {
        "error": {
            "code": "NOT_FOUND",
            "message": "Not Found",
            "details": {},
            "request_id": "req_missing_01",
        }
    }


def test_app_error_and_unhandled_500_return_standard_envelope() -> None:
    app = create_app(Settings(app_env="test"))

    @app.get("/_test/app-error")
    async def trigger_app_error() -> None:
        raise AppError(
            status_code=400,
            code="BAD_INPUT",
            message="Invalid input provided.",
            details={"field": "name"},
        )

    @app.get("/_test/crash")
    async def trigger_crash() -> None:
        raise RuntimeError("sensitive internal connection string postgresql://user:secret@host/db")

    client = TestClient(app, raise_server_exceptions=False)

    app_err_resp = client.get("/_test/app-error", headers={"X-Request-ID": "req_app_err_1"})
    assert app_err_resp.status_code == 400
    assert app_err_resp.json() == {
        "error": {
            "code": "BAD_INPUT",
            "message": "Invalid input provided.",
            "details": {"field": "name"},
            "request_id": "req_app_err_1",
        }
    }

    crash_resp = client.get("/_test/crash", headers={"X-Request-ID": "req_crash_500"})
    assert crash_resp.status_code == 500
    crash_body = crash_resp.json()
    assert crash_body == {
        "error": {
            "code": "INTERNAL_ERROR",
            "message": "An unexpected internal error occurred.",
            "details": {},
            "request_id": "req_crash_500",
        }
    }
    assert "postgresql://" not in json.dumps(crash_body)
    assert "RuntimeError" not in json.dumps(crash_body)


def test_json_formatter_redacts_secrets_and_includes_request_id() -> None:
    formatter = JsonFormatter()
    set_request_id("req_log_abc123")
    try:
        record = logging.LogRecord(
            name="app.test",
            level=logging.INFO,
            pathname=__file__,
            lineno=1,
            msg="auth header Bearer super-secret-jwt-token and postgresql://admin:pw123@db/app",
            args=(),
            exc_info=None,
        )
        record.supabase_service_role_key = "service-role-secret"
        record.nested = {"access_token": "tok-123", "safe_field": "ok"}

        parsed = json.loads(formatter.format(record))
    finally:
        set_request_id(None)

    assert parsed["service"] == "api"
    assert parsed["request_id"] == "req_log_abc123"
    assert parsed["supabase_service_role_key"] == "[REDACTED]"
    assert parsed["nested"] == {"access_token": "[REDACTED]", "safe_field": "ok"}
    assert "super-secret-jwt-token" not in parsed["event"]
    assert "pw123" not in parsed["event"]
    assert redact_string("Bearer abc.def.ghi") == "Bearer [REDACTED]"
    assert redact_value({"password": "123", "id": "u1"}) == {
        "password": "[REDACTED]",
        "id": "u1",
    }
