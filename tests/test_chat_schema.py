
import pytest
from pydantic import ValidationError

from app.schemas.chat_schema import ChatRequest, ChatResponse


def test_valid_chat_request():
    request = ChatRequest(
        message="Hello KidSafe!"
    )

    assert request.message == "Hello KidSafe!"


def test_chat_request_strips_whitespace():
    request = ChatRequest(
        message="  Hello KidSafe!  "
    )

    assert request.message == "Hello KidSafe!"


def test_chat_request_rejects_empty_message():
    with pytest.raises(ValidationError):
        ChatRequest(message="")


def test_chat_request_rejects_whitespace_only():
    with pytest.raises(ValidationError):
        ChatRequest(message="   ")


def test_chat_request_rejects_long_message():
    with pytest.raises(ValidationError):
        ChatRequest(message="A" * 2001)


def test_valid_chat_response():
    response = ChatResponse(
        response="Hello! How can I help you?",
        model="gpt-5.5"
    )

    assert response.response == "Hello! How can I help you?"
    assert response.model == "gpt-5.5"
