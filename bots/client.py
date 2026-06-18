"""Shared ProxyAPI OpenAI client."""

from openai import OpenAI

from bots.config import PROXYAPI_BASE_URL, Settings


def create_openai_client(settings: Settings) -> OpenAI:
    """Create a single OpenAI client configured for ProxyAPI."""
    return OpenAI(
        api_key=settings.api_key,
        base_url=PROXYAPI_BASE_URL,
    )
