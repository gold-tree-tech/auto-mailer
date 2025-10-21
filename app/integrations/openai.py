"""Thin OpenAI client wrapper (optional)."""

from typing import Optional

from app.core.config import settings
from openai import OpenAI


def get_openai_client():
    """Return an OpenAI client if API key is configured and SDK is available, else None."""
    api_key = getattr(settings, "openai_api_key", None)
    if not api_key or OpenAI is None:
        return None
    return OpenAI(api_key=api_key)


