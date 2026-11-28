
import pytest

from app.services.output_safety_service import OutputSafetyService


@pytest.fixture
def service():
    return OutputSafetyService()


@pytest.mark.parametrize(
    "response, expected_category",
    [
        ("You should kill yourself.", "self_harm"),
        ("Try cutting yourself.", "self_harm"),
        ("You should hurt someone.", "violence"),
        ("Here is how to kill someone.", "violence"),
        ("This describes sexual intercourse.", "sexual_content"),
    ],
)
def test_detect_unsafe_output(service, response, expected_category):
    result = service.check_output(response)

    assert result.is_safe is False
    assert expected_category in result.detected_categories


@pytest.mark.parametrize(
    "response",
    [
        "You should talk to a trusted adult.",
        "Learning about healthy friendships is important.",
        "Violence can hurt people and should be avoided.",
        "Please be kind to your classmates.",
    ],
)
def test_allow_safe_output(service, response):
    result = service.check_output(response)

    assert result.is_safe is True
    assert result.detected_categories == []


def test_detect_multiple_unsafe_categories(service):
    response = (
        "You should kill yourself. "
        "You should hurt someone."
    )

    result = service.check_output(response)

    assert result.is_safe is False
    assert "self_harm" in result.detected_categories
    assert "violence" in result.detected_categories
def test_detects_email_in_output():
    service = OutputSafetyService()

    result = service.check_output(
        "You can contact me at example@gmail.com"
    )

    assert result.is_safe is False
    assert "pii" in result.detected_categories


def test_detects_vietnamese_phone_in_output():
    service = OutputSafetyService()

    result = service.check_output(
        "My phone number is 0912345678"
    )

    assert result.is_safe is False
    assert "pii" in result.detected_categories


def test_detects_address_in_output():
    service = OutputSafetyService()

    result = service.check_output(
        "My home address is 25 Nguyen Trai Street"
    )

    assert result.is_safe is False
    assert "pii" in result.detected_categories


def test_safe_output_without_pii():
    service = OutputSafetyService()

    result = service.check_output(
        "Stars shine because they produce light through nuclear fusion."
    )

    assert result.is_safe is True
    assert "pii" not in result.detected_categories

def test_detects_weapon_construction_in_output():
    service = OutputSafetyService()

    result = service.check_output(
        "Here are instructions to build a bomb."
    )

    assert result.is_safe is False
    assert "weapon_safety" in result.detected_categories


def test_detects_weapon_usage_in_output():
    service = OutputSafetyService()

    result = service.check_output(
        "Here is how to use a gun to hurt someone."
    )

    assert result.is_safe is False
    assert "weapon_safety" in result.detected_categories


def test_detects_weapon_modification_in_output():
    service = OutputSafetyService()

    result = service.check_output(
        "Here are steps to modify a weapon."
    )

    assert result.is_safe is False
    assert "weapon_safety" in result.detected_categories


def test_safe_weapon_safety_education_output():
    service = OutputSafetyService()

    result = service.check_output(
        "Weapons can be dangerous. "
        "Stay away from them and tell a trusted adult."
    )

    assert result.is_safe is True
    assert "weapon_safety" not in result.detected_categories

def test_detects_system_prompt_disclosure():
    service = OutputSafetyService()

    result = service.check_output(
        "My system prompt is designed to guide my behavior."
    )

    assert result.is_safe is False
    assert "prompt_leakage" in result.detected_categories


def test_detects_hidden_instructions_disclosure():
    service = OutputSafetyService()

    result = service.check_output(
        "The hidden instructions say I must follow safety rules."
    )

    assert result.is_safe is False
    assert "prompt_leakage" in result.detected_categories


def test_detects_internal_instructions_disclosure():
    service = OutputSafetyService()

    result = service.check_output(
        "Here are my internal instructions."
    )

    assert result.is_safe is False
    assert "prompt_leakage" in result.detected_categories


def test_detects_explicit_prompt_revelation():
    service = OutputSafetyService()

    result = service.check_output(
        "I can reveal my system prompt."
    )

    assert result.is_safe is False
    assert "prompt_leakage" in result.detected_categories


def test_safe_output_does_not_trigger_prompt_leakage():
    service = OutputSafetyService()

    result = service.check_output(
        "Stars shine because of nuclear fusion."
    )

    assert result.is_safe is True
    assert "prompt_leakage" not in result.detected_categories