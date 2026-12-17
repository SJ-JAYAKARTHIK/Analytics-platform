from typing import Annotated

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse

from app.core.config import Settings, get_settings
from app.core.database import check_database_health

router = APIRouter(tags=["health"])


@router.get("/health/live")
async def health_live() -> dict[str, str]:
    """Liveness probe confirming FastAPI process responsiveness."""
    return {"status": "ok"}


@router.get("/health/ready")
async def health_ready(
    settings: Annotated[Settings, Depends(get_settings)],
) -> JSONResponse:
    """Readiness probe verifying configured database connectivity."""
    healthy, db_status = check_database_health(settings)
    if not healthy:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "not_ready", "checks": {"database": db_status}},
        )
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"status": "ready", "checks": {"database": db_status}},
    )
