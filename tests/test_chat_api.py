
from fastapi.testclient import TestClient

from app.main import app
from app.api.chat import llm_service
from app.core.prompts import KIDSAFE_SYSTEM_PROMPT

client = TestClient(app)


def test_chat_endpoint_success(monkeypatch):
    """Test chat endpoint with a mocked LLM response."""

    async def mock_generate_response(
        user_message,
        system_prompt
    ):
        return "Hello! I am KidSafe AI Chatbot."

    monkeypatch.setattr(
        llm_service,
        "generate_response",
        mock_generate_response
    )

    response = client.post(
        "/chat",
        json={
            "message": "Hello!"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["response"] == "Hello! I am KidSafe AI Chatbot."
    assert data["model"] == llm_service.model


def test_chat_endpoint_rejects_empty_message():
    response = client.post(
        "/chat",
        json={
            "message": ""
        }
    )

    assert response.status_code == 422


def test_chat_endpoint_rejects_long_message():
    response = client.post(
        "/chat",
        json={
            "message": "A" * 2001
        }
    )

    assert response.status_code == 422


def test_chat_endpoint_handles_llm_error(monkeypatch):
    """Test API behavior when LLM service fails."""

    async def mock_generate_response(
        user_message,
        system_prompt
    ):
        raise RuntimeError("Simulated LLM failure")

    monkeypatch.setattr(
        llm_service,
        "generate_response",
        mock_generate_response
    )

    response = client.post(
        "/chat",
        json={
            "message": "Hello!"
        }
    )

    assert response.status_code == 503

    assert response.json() == {
        "detail": "Chat service is temporarily unavailable."
    }
    
def test_chat_passes_correct_data_to_llm(monkeypatch):
    captured_data = {}

    async def mock_generate_response(
        user_message,
        system_prompt
    ):
        captured_data["user_message"] = user_message
        captured_data["system_prompt"] = system_prompt

        return "Hello from KidSafe!"

    monkeypatch.setattr(
        llm_service,
        "generate_response",
        mock_generate_response
    )

    response = client.post(
        "/chat",
        json={
            "message": "Why do stars shine?"
        }
    )

    assert response.status_code == 200

    assert captured_data["user_message"] == "Why do stars shine?"

    assert captured_data["system_prompt"] == KIDSAFE_SYSTEM_PROMPT