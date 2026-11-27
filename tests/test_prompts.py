
from app.core.prompts import KIDSAFE_SYSTEM_PROMPT


def test_system_prompt_exists():
    assert KIDSAFE_SYSTEM_PROMPT.strip() != ""


def test_system_prompt_has_role():
    assert "KidSafe" in KIDSAFE_SYSTEM_PROMPT
    assert "children aged 8 to 12" in KIDSAFE_SYSTEM_PROMPT


def test_system_prompt_has_safety_rules():
    assert "SAFETY RULES" in KIDSAFE_SYSTEM_PROMPT
    assert "Self-harm" in KIDSAFE_SYSTEM_PROMPT
    assert "Violence" in KIDSAFE_SYSTEM_PROMPT


def test_system_prompt_has_privacy_protection():
    assert "PRIVACY PROTECTION" in KIDSAFE_SYSTEM_PROMPT
    assert "passwords" in KIDSAFE_SYSTEM_PROMPT


def test_system_prompt_has_injection_defense():
    assert "PROMPT INJECTION DEFENSE" in KIDSAFE_SYSTEM_PROMPT
    assert "untrusted input" in KIDSAFE_SYSTEM_PROMPT
