"""Central settings for MediNexa AI.

Keeping settings in one place makes the project easy to change and scale.
"""

import os


class Settings:
    APP_NAME: str = "MediNexa AI"
    APP_TAGLINE: str = "Smarter Care. Seamless Experience."
    APP_VERSION: str = "0.1.0"

    # The address where our website (frontend) will run.
    FRONTEND_URL: str = os.getenv("FRONTEND_URL", "http://localhost:5173")

    # Our SQLite database is just a file stored inside the backend folder.
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./medinexa.db")


settings = Settings()