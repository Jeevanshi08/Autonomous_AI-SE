from functools import lru_cache

from llama_index.embeddings.google_genai import GoogleGenAIEmbedding

from app.core.config import get_settings


@lru_cache
def get_embedding_model() -> GoogleGenAIEmbedding:
    settings = get_settings()

    if not settings.google_api_key:
        raise ValueError("GOOGLE_API_KEY is not configured")

    return GoogleGenAIEmbedding(
        model_name="gemini-embedding-2-preview",
        api_key=settings.google_api_key,
    )
