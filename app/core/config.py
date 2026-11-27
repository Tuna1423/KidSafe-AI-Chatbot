
import os
from pathlib import Path

from dotenv import load_dotenv


# Locate the project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables from .env
load_dotenv(BASE_DIR / ".env")


class Settings:
    """Central configuration for KidSafe AI Chatbot."""

    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY")

    OPENAI_MODEL: str = os.getenv(
        "OPENAI_MODEL",
        "gpt-5.5"
    )


settings = Settings()


def validate_openai_settings():
    """Check whether the required OpenAI configuration exists."""

    if not settings.OPENAI_API_KEY:
        raise ValueError(
            "OPENAI_API_KEY is missing. Please check your .env file."
        )

    if not settings.OPENAI_MODEL:
        raise ValueError(
            "OPENAI_MODEL is missing. Please check your .env file."
        )
