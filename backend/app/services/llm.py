from functools import lru_cache

from google import genai

from app.core.config import get_settings


@lru_cache
def get_gemini_client() -> genai.Client:
    settings = get_settings()

    if not settings.google_api_key:
        raise ValueError("GOOGLE_API_KEY is not configured")

    return genai.Client(
        api_key=settings.google_api_key,
    )


def get_primary_model() -> str:
    return get_settings().gemini_model


def get_fast_model() -> str:
    return get_settings().gemini_fast_model
