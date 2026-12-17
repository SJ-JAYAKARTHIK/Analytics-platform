import json
import logging
import re
from contextvars import ContextVar
from datetime import UTC, datetime
from typing import Any

_request_id_ctx: ContextVar[str | None] = ContextVar("request_id", default=None)

REDACTED_VALUE = "[REDACTED]"

_SENSITIVE_KEY_PARTS = (
    "password",
    "passwd",
    "token",
    "secret",
    "authorization",
    "cookie",
    "api_key",
    "apikey",
    "service_role",
    "database_url",
    "dsn",
)

_BEARER_PATTERN = re.compile(r"(?i)(bearer\s+)[A-Za-z0-9\-._~+/]+=*")
_URI_CREDS_PATTERN = re.compile(r"([a-zA-Z][a-zA-Z0-9+.-]*://[^:/@\s]+:)([^@\s]+)(@)")


def set_request_id(request_id: str | None) -> None:
    """Store the correlation request_id in the current async/thread context."""
    _request_id_ctx.set(request_id)


def get_request_id() -> str | None:
    """Return the active correlation request_id if set."""
    return _request_id_ctx.get()


def redact_string(value: str) -> str:
    """Redact Bearer tokens and embedded URI passwords from log text."""
    redacted = _BEARER_PATTERN.sub(rf"\1{REDACTED_VALUE}", value)
    redacted = _URI_CREDS_PATTERN.sub(rf"\1{REDACTED_VALUE}\3", redacted)
    return redacted


def _is_sensitive_key(key: str) -> bool:
    lowered = key.lower()
    return any(part in lowered for part in _SENSITIVE_KEY_PARTS)


def redact_value(value: Any, *, key: str | None = None) -> Any:
    """Recursively redact sensitive keys and credential patterns."""
    if key is not None and _is_sensitive_key(key):
        return REDACTED_VALUE
    if isinstance(value, dict):
        return {str(k): redact_value(v, key=str(k)) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [redact_value(item) for item in value]
    if isinstance(value, str):
        return redact_string(value)
    return value


class JsonFormatter(logging.Formatter):
    """Single-line JSON log formatter with correlation ID and secret redaction."""

    _RESERVED_RECORD_ATTRS = frozenset(
        {
            "name",
            "msg",
            "args",
            "levelname",
            "levelno",
            "pathname",
            "filename",
            "module",
            "exc_info",
            "exc_text",
            "stack_info",
            "lineno",
            "funcName",
            "created",
            "msecs",
            "relativeCreated",
            "thread",
            "threadName",
            "processName",
            "process",
            "message",
            "asctime",
            "taskName",
        }
    )

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
            "level": record.levelname,
            "service": "api",
            "logger": record.name,
            "request_id": get_request_id(),
            "event": redact_string(record.getMessage()),
        }

        for attr_key, attr_val in record.__dict__.items():
            if attr_key in self._RESERVED_RECORD_ATTRS or attr_key.startswith("_"):
                continue
            payload[attr_key] = redact_value(attr_val, key=attr_key)

        if record.exc_info:
            exc_type = record.exc_info[0].__name__ if record.exc_info[0] else "Exception"
            payload["exception_type"] = exc_type

        return json.dumps(payload, default=str, ensure_ascii=False)


def configure_logging(level: str = "INFO") -> None:
    """Configure root logger for structured single-line JSON output."""
    root = logging.getLogger()
    root.setLevel(level.upper())

    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    root.handlers = [handler]


def get_logger(name: str) -> logging.Logger:
    """Return a named application logger."""
    return logging.getLogger(name)
