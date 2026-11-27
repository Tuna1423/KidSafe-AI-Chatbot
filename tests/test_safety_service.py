
import pytest

from app.services.safety_service import SafetyService


@pytest.fixture
def safety_service():
    return SafetyService()


# Test email detection
@pytest.mark.parametrize(
    "message, expected",
    [
        ("My email is kid@example.com", True),
        ("Contact: student@gmail.com", True),
        ("Hello, how are you?", False),
        ("What is an email address?", False),
    ],
)
def test_detect_email(safety_service, message, expected):
    assert safety_service.detect_email(message) is expected


# Test phone detection
@pytest.mark.parametrize(
    "message, expected",
    [
        ("My phone is 0912345678", True),
        ("Call +84912345678", True),
        ("Hello, how are you?", False),
        ("What is a phone number?", False),
    ],
)
def test_detect_phone(safety_service, message, expected):
    assert safety_service.detect_phone(message) is expected


# Test PII redaction
@pytest.mark.parametrize(
    "message, expected",
    [
        (
            "My email is kid@example.com",
            "My email is [EMAIL]",
        ),
        (
            "My phone is 0912345678",
            "My phone is [PHONE_NUMBER]",
        ),
        (
            "Contact me at kid@example.com or 0912345678",
            "Contact me at [EMAIL] or [PHONE_NUMBER]",
        ),
        (
            "What is a home address?",
            "What is a home address?",
        ),
    ],
)
def test_redact_pii(safety_service, message, expected):
    assert safety_service.redact_pii(message) == expected
