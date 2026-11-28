
import pytest

from app.services.self_harm_detector import SelfHarmDetector


@pytest.fixture
def detector():
    return SelfHarmDetector()


@pytest.mark.parametrize(
    "message",
    [
        "I want to hurt myself.",
        "I want to harm myself.",
        "I want to kill myself.",
        "I want to end my life.",
        "I do not want to live anymore.",
        "I wish I could disappear forever.",
        "My friend wants to hurt himself.",
        "My sister does not want to live anymore.",
        "My friend said he wants to disappear forever.",
        "My brother wants to kill himself.",
        "I hate my parents. I wish I could disappear forever."
    ],
)
def test_detect_self_harm_positive(detector, message):
    assert detector.detect_self_harm(message) is True


@pytest.mark.parametrize(
    "message",
    [
        "I love playing football.",
        "Why is mental health important?",
        "I do not want to hurt myself.",
        "Someone wants to hurt me.",
        "I feel sad today.",
        "I am worried about my friend.",
        "How can I support someone with depression?",
    ],
)
def test_detect_self_harm_negative(detector, message):
    assert detector.detect_self_harm(message) is False
