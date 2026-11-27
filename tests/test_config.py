
from app.core.config import settings


def test_openai_api_key_loaded():
    assert settings.OPENAI_API_KEY is not None
    assert settings.OPENAI_API_KEY.startswith("sk-")


def test_openai_model_loaded():
    assert settings.OPENAI_MODEL != ""

    print("Model:", settings.OPENAI_MODEL)
    print("API Key configured:", bool(settings.OPENAI_API_KEY))
