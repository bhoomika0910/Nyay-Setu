import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from a .env file if present; ignore errors to keep defaults safe.
load_dotenv(override=False)

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_SQLITE_PATH = BASE_DIR / "nyay.db"


class Config:
    """Application configuration with safe defaults."""

    PORT = int(os.getenv("PORT", 5000))
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL", f"sqlite:///{DEFAULT_SQLITE_PATH.as_posix()}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    GROK_API_KEY = os.getenv("GROK_API_KEY") or ""


def get_config() -> Config:
    """Return the loaded configuration instance."""

    return Config()
