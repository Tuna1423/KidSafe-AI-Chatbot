
import asyncio
from types import SimpleNamespace

from app.services.llm_service import llm_service


class MockResponses:
    async def create(self, **kwargs):
        # Simulate an OpenAI response
        return SimpleNamespace(
            output_text="Hello! I am KidSafe AI Chatbot."
        )


class MockClient:
    def __init__(self):
        self.responses = MockResponses()


def test_generate_response(monkeypatch):
    # Replace the real OpenAI client with a mock client
    monkeypatch.setattr(
        llm_service,
        "client",
        MockClient()
    )

    result = asyncio.run(
        llm_service.generate_response(
            user_message="Hello!",
            system_prompt="You are a friendly chatbot."
        )
    )

    assert result == "Hello! I am KidSafe AI Chatbot."
