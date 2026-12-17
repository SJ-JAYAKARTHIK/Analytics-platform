from typing import Any

from fastapi import HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.logging import get_logger, get_request_id

logger = get_logger(__name__)


class AppError(Exception):
    """Base domain/application exception mapped to the standard error envelope."""

    def __init__(
        self,
        *,
        status_code: int,
        code: str,
        message: str,
        details: dict[str, Any] | list[Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.message = message
        self.details = details


def _resolve_request_id(request: Request) -> str:
    state_request_id = getattr(request.state, "request_id", None)
    if isinstance(state_request_id, str) and state_request_id:
        return state_request_id
    ctx_request_id = get_request_id()
    if ctx_request_id:
        return ctx_request_id
    return "req_unknown"


def error_envelope(
    *,
    status_code: int,
    code: str,
    message: str,
    request_id: str,
    details: dict[str, Any] | list[Any] | None = None,
) -> JSONResponse:
    """Build standard API error JSON response."""
    return JSONResponse(
        status_code=status_code,
        content={
            "error": {
                "code": code,
                "message": message,
                "details": details if details is not None else {},
                "request_id": request_id,
            }
        },
    )


async def app_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle typed AppError exceptions."""
    assert isinstance(exc, AppError)
    return error_envelope(
        status_code=exc.status_code,
        code=exc.code,
        message=exc.message,
        details=exc.details,
        request_id=_resolve_request_id(request),
    )


async def http_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Normalize FastAPI/Starlette HTTPException to the standard error envelope."""
    assert isinstance(exc, (HTTPException, StarletteHTTPException))
    code = f"HTTP_{exc.status_code}"
    if exc.status_code == status.HTTP_404_NOT_FOUND:
        code = "NOT_FOUND"
    elif exc.status_code == status.HTTP_401_UNAUTHORIZED:
        code = "UNAUTHORIZED"
    elif exc.status_code == status.HTTP_403_FORBIDDEN:
        code = "FORBIDDEN"

    message = exc.detail if isinstance(exc.detail, str) else "Request could not be completed."
    details: dict[str, Any] | list[Any] = (
        exc.detail if isinstance(exc.detail, (dict, list)) else {}
    )

    return error_envelope(
        status_code=exc.status_code,
        code=code,
        message=message,
        details=details,
        request_id=_resolve_request_id(request),
    )


async def validation_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Normalize Pydantic/FastAPI request validation failures."""
    assert isinstance(exc, RequestValidationError)
    safe_errors = [
        {
            "loc": [str(part) for part in err.get("loc", ())],
            "msg": str(err.get("msg", "Invalid value")),
            "type": str(err.get("type", "validation_error")),
        }
        for err in exc.errors()
    ]
    return error_envelope(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        code="VALIDATION_ERROR",
        message="Request validation failed.",
        details={"errors": safe_errors},
        request_id=_resolve_request_id(request),
    )


async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Catch unhandled server errors without leaking stack traces or internals."""
    request_id = _resolve_request_id(request)
    logger.error(
        "unhandled_server_error",
        extra={
            "method": request.method,
            "path": request.url.path,
            "exception_class": type(exc).__name__,
        },
    )
    return error_envelope(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        code="INTERNAL_ERROR",
        message="An unexpected internal error occurred.",
        details={},
        request_id=request_id,
    )
