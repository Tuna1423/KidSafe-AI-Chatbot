
from openai import AsyncOpenAI

from app.core.config import settings


class LLMService:
    """Handle communication with OpenAI LLM."""

    def __init__(self):
        if not settings.OPENAI_API_KEY:
            raise ValueError("OpenAI API Key is not configured.")

        self.client = AsyncOpenAI(
            api_key=settings.OPENAI_API_KEY
        )

        self.model = settings.OPENAI_MODEL

    async def generate_response(
        self,
        user_message: str,
        system_prompt: str
    ) -> str:
        """Generate a response using OpenAI."""

        response = await self.client.responses.create(
            model=self.model,
            instructions=system_prompt,
            input=user_message
        )

        return response.output_text

    async def close(self):
        """Close the OpenAI client."""
        await self.client.close()


llm_service = LLMService()
