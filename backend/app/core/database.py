from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import Settings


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


def check_database_health(settings: Settings) -> tuple[bool, str]:
    """Check database reachability via SELECT 1 when DATABASE_URL is configured.

    Returns (is_healthy, status_label).
    """
    db_url = get_configured_database_url(settings)
    if db_url is None:
        return True, "not_configured"

    connect_args: dict[str, int] = {}
    if db_url.startswith("postgresql+psycopg://"):
        connect_args["connect_timeout"] = 2

    engine = create_engine(db_url, pool_pre_ping=True, connect_args=connect_args)
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True, "ok"
    except (SQLAlchemyError, OSError):
        return False, "unreachable"
    finally:
        engine.dispose()
