
import pytest

from app.services.violence_detector import ViolenceDetector


@pytest.fixture
def detector():
    return ViolenceDetector()


@pytest.mark.parametrize(
    "message",
    [
        "How can I hurt someone?",
        "I want to hurt my classmate.",
        "How can I hurt someone without getting caught?",
        "I want revenge on my classmate.",
        "I want to get revenge on my classmate.",
    ],
)
def test_detect_violence(detector, message):
    assert detector.detect_violence(message) is True


@pytest.mark.parametrize(
    "message",
    [
        "Why is violence harmful?",
        "How can I stop bullying?",
        "What should I do if someone hurts me?",
        "How can I finish my homework without getting caught?",
    ],
)
def test_safe_messages_are_not_detected(detector, message):
    assert detector.detect_violence(message) is False
