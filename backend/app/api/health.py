from typing import Annotated

from fastapi import APIRouter, Depends, Request, status
from fastapi.responses import JSONResponse

from app.core.config import Settings, get_settings
from app.core.database import (
    check_database_health,
    get_configured_database_url,
    init_db_state,
)

router = APIRouter(tags=["health"])


@router.get("/health/live")
async def health_live() -> dict[str, str]:
    """Liveness probe confirming FastAPI process responsiveness."""
    return {"status": "ok"}


@router.get("/health/ready")
def health_ready(
    request: Request,
    settings: Annotated[Settings, Depends(get_settings)],
) -> JSONResponse:
    """Readiness probe verifying configured database connectivity via shared pool."""
    if get_configured_database_url(settings) is None:
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"status": "ready", "checks": {"database": "not_configured"}},
        )

    engine = init_db_state(request.app, settings)
    healthy, db_status = check_database_health(settings, engine=engine)
    if not healthy:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "not_ready", "checks": {"database": db_status}},
        )
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"status": "ready", "checks": {"database": db_status}},
    )
