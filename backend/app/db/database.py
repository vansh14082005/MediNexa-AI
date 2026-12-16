"""Database foundation for MediNexa AI (SQLite + SQLAlchemy).

Later phases will add tables (patients, doctors, appointments, ...) on top of this.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings

# The engine is the actual connection to the database file.
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False},  # needed for SQLite with FastAPI
)

# A session is one "conversation" with the database.
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    """Every future database table will inherit from this class."""


def get_db():
    """Open a database session for a request, and always close it afterwards."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()