"""Application configuration from environment."""

from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv
import os


DEFAULT_MODEL = "gpt-4o-mini"
DEFAULT_DB_PATH = Path("data/nero_context.db")
MAX_CONTEXT_MESSAGES = 20
PROXYAPI_BASE_URL = "https://api.proxyapi.ru/openai/v1"
API_KEY_ENV = "PRXYAPI_API_KEY"
MODEL_ENV = "OPENAI_MODEL"


@dataclass(frozen=True)
class Settings:
    """Runtime settings loaded from ``.env`` and environment."""

    api_key: str
    model: str
    db_path: Path


def load_settings() -> Settings:
    """Load and validate settings from ``.env``."""
    load_dotenv()
    api_key = os.getenv(API_KEY_ENV, "").strip()
    if not api_key:
        msg = f"{API_KEY_ENV} is not set in environment or .env"
        raise ValueError(msg)

    model = os.getenv(MODEL_ENV, DEFAULT_MODEL).strip() or DEFAULT_MODEL
    return Settings(
        api_key=api_key,
        model=model,
        db_path=DEFAULT_DB_PATH,
    )
