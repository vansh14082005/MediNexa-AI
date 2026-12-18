"""Central settings for MediNexa AI.

Keeping settings in one place makes the project easy to change and scale.
"""

import os


class Settings:
    APP_NAME: str = "MediNexa AI"
    APP_TAGLINE: str = "Smarter Care. Seamless Experience."
    APP_VERSION: str = "0.2.0"

    # The address where our website (frontend) will run.
    FRONTEND_URL: str = os.getenv("FRONTEND_URL", "http://localhost:5173")

    # Our SQLite database is just a file stored inside the backend folder.
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./medinexa.db")

    # Login security.
    # The fallback key below is for local development ONLY.
    # In a real deployment, set SECRET_KEY as an environment variable.
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-only-change-me-before-deploying")
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60


settings = Settings()