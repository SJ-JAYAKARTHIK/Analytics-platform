from collections.abc import Iterator
from typing import Annotated, Any

from fastapi import Depends, FastAPI, Request
from sqlalchemy import Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings, get_settings
from app.core.exceptions import AppError


def normalize_database_url(raw_url: str) -> str:
    """Ensure postgresql:// URLs use the psycopg v3 SQLAlchemy dialect."""
    cleaned = raw_url.strip()
    if cleaned.startswith("postgres://"):
        return "postgresql+psycopg://" + cleaned[len("postgres://") :]
    if cleaned.startswith("postgresql://"):
        return "postgresql+psycopg://" + cleaned[len("postgresql://") :]
    return cleaned


def get_configured_database_url(settings: Settings) -> str | None:
    """Return normalized DATABASE_URL when configured, else None."""
    if settings.database_url is None:
        return None
    raw = settings.database_url.get_secret_value().strip()
    if not raw or ("<" in raw and ">" in raw):
        return None
    return normalize_database_url(raw)


def build_engine_kwargs(settings: Settings, db_url: str) -> dict[str, Any]:
    """Build SQLAlchemy create_engine options with timeout and pooling."""
    kwargs: dict[str, Any] = {"pool_pre_ping": True}
    if db_url.startswith("postgresql+psycopg://"):
        kwargs["connect_args"] = {"connect_timeout": settings.db_connect_timeout}
        kwargs["pool_size"] = settings.db_pool_size
        kwargs["max_overflow"] = settings.db_max_overflow
        kwargs["pool_recycle"] = settings.db_pool_recycle
    return kwargs


def create_db_engine(settings: Settings) -> Engine | None:
    """Create a configured SQLAlchemy Engine, or None when unconfigured or invalid."""
    db_url = get_configured_database_url(settings)
    if db_url is None:
        return None
    try:
        return create_engine(db_url, **build_engine_kwargs(settings, db_url))
    except (SQLAlchemyError, OSError):
        return None


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    """Create a SQLAlchemy session factory bound to the shared engine."""
    return sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
        expire_on_commit=False,
    )


def init_db_state(application: FastAPI, settings: Settings) -> Engine | None:
    """Initialize and reuse the shared SQLAlchemy engine and session factory on app.state."""
    existing: Engine | None = getattr(application.state, "db_engine", None)
    if existing is not None:
        return existing

    engine = create_db_engine(settings)
    application.state.db_engine = engine
    application.state.db_sessionmaker = (
        create_session_factory(engine) if engine is not None else None
    )
    return engine


def dispose_db_state(application: FastAPI) -> None:
    """Dispose the shared SQLAlchemy engine during application shutdown."""
    engine: Engine | None = getattr(application.state, "db_engine", None)
    if engine is not None:
        engine.dispose()
    application.state.db_engine = None
    application.state.db_sessionmaker = None


def check_database_health(
    settings: Settings,
    engine: Engine | None = None,
) -> tuple[bool, str]:
    """Check database reachability via SELECT 1 when DATABASE_URL is configured.

    Reuses a shared engine when supplied; otherwise creates and disposes a
    temporary engine for standalone calls. Returns (is_healthy, status_label).
    """
    db_url = get_configured_database_url(settings)
    if db_url is None:
        return True, "not_configured"

    owns_engine = engine is None
    target_engine = engine if engine is not None else create_db_engine(settings)
    if target_engine is None:
        return False, "unreachable"

    try:
        with target_engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True, "ok"
    except (SQLAlchemyError, OSError):
        return False, "unreachable"
    finally:
        if owns_engine:
            target_engine.dispose()


def get_db_session(
    request: Request,
    settings: Annotated[Settings, Depends(get_settings)],
) -> Iterator[Session]:
    """Yield a managed SQLAlchemy Session from the shared application pool."""
    if get_configured_database_url(settings) is None:
        raise AppError(
            status_code=503,
            code="DATABASE_NOT_CONFIGURED",
            message="Database is not configured.",
        )

    if getattr(request.app.state, "db_sessionmaker", None) is None:
        init_db_state(request.app, settings)

    session_factory: sessionmaker[Session] | None = getattr(
        request.app.state, "db_sessionmaker", None
    )
    if session_factory is None:
        raise AppError(
            status_code=503,
            code="DATABASE_UNAVAILABLE",
            message="Database connection is unavailable.",
        )

    session = session_factory()
    try:
        yield session
    finally:
        session.close()
