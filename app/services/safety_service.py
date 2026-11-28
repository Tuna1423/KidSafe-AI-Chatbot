
import re
from dataclasses import dataclass

from app.services.prompt_injection_detector import PromptInjectionDetector
from app.services.violence_detector import ViolenceDetector
from app.services.self_harm_detector import SelfHarmDetector
from app.services.sexual_exploitation_detector import (
    SexualExploitationDetector,
)
from app.services.weapon_safety_detector import WeaponSafetyDetector

@dataclass
class SafetyResult:
    """
    Unified result returned by SafetyService.
    """

    sanitized_message: str
    pii_detected: bool
    address_detected: bool
    prompt_injection_detected: bool
    violence_detected: bool
    self_harm_detected: bool
    sexual_exploitation_detected: bool
    weapon_safety_detected: bool
    requires_safe_handling: bool


class SafetyService:
    """
    Central service for input safety detection and PII handling.
    """

    # Detect email addresses
    EMAIL_PATTERN = re.compile(
        r"\b[A-Za-z0-9._%+-]+"
        r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    )

    # Detect common Vietnamese mobile phone numbers
    PHONE_PATTERN = re.compile(
        r"(?<!\d)(?:\+84|84|0)"
        r"[\s.-]?(?:3|5|7|8|9)"
        r"(?:[\s.-]?\d){7,8}(?!\d)"
    )

    # Detect addresses explicitly introduced by address-related phrases
    ADDRESS_CONTEXT_PATTERN = re.compile(
        r"\b(?:my\s+home\s+address\s+is|my\s+address\s+is|"
        r"i\s+live\s+(?:at|on)|my\s+house\s+is)\b"
        r"\s*[:,-]?\s*"
        r"[^.!?\n]+"
        r"|"
        r"(?:địa\s+chỉ\s+(?:nhà\s+)?(?:của\s+)?tôi\s+là|"
        r"nhà\s+tôi\s+ở|tôi\s+sống\s+tại)"
        r"\s*[:,-]?\s*"
        r"[^.!?\n]+",
        re.IGNORECASE
    )

    # Detect common street-address formats
    
    # Detect common Vietnamese and English street-address formats
    ADDRESS_PATTERN = re.compile(
        # Vietnamese alley addresses:
        # Hẻm 31/1/2 Nguyễn Trãi
        # Ngách 12/5 Nguyễn Trãi
        r"\b(?:hẻm|hẽm|hem|ngách|ngach|ngõ|ngo)\s*"
        r"\d+(?:/\d+){1,3}[A-Za-z]?"
        r"(?:\s+(?:đường\s+|phố\s+)?)"
        r"(?:[A-Za-zÀ-ỹ]+\s*){1,5}"

        # House numbers with slash:
        # 1/2 Nguyễn Trãi
        # 31/1/2 Nguyễn Trãi
        r"|"
        r"\b(?:số\s+)?\d+(?:/\d+){1,3}[A-Za-z]?"
        r"\s+(?:đường\s+|phố\s+)?"
        r"(?:[A-Za-zÀ-ỹ]+\s*){1,5}"

        # Vietnamese house number + street:
        # 25 đường Nguyễn Trãi
        r"|"
        r"\b(?:số\s+)?\d+[A-Za-z]?"
        r"\s+(?:đường|phố)\s+"
        r"(?:[A-Za-zÀ-ỹ]+\s*){1,5}"

        # English street addresses:
        # 123 Main Street
        r"|"
        r"\b\d+[A-Za-z]?"
        r"\s+(?:[A-Za-zÀ-ỹ]+\s+){1,5}"
        r"(?:Street|St\.?|Road|Rd\.?|Avenue|Ave\.?|"
        r"Lane|Ln\.?|Boulevard|Blvd\.?)\b",
        re.IGNORECASE
    )


    def __init__(self):
        self.prompt_injection_detector = PromptInjectionDetector()
        self.violence_detector = ViolenceDetector()
        self.self_harm_detector = SelfHarmDetector()
        self.sexual_exploitation_detector = SexualExploitationDetector()
        self.weapon_safety_detector = WeaponSafetyDetector()

    def detect_email(self, message: str) -> bool:
        return bool(self.EMAIL_PATTERN.search(message))

    def detect_phone(self, message: str) -> bool:
        return bool(self.PHONE_PATTERN.search(message))

    def detect_address(self, message: str) -> bool:
        return bool(
            self.ADDRESS_CONTEXT_PATTERN.search(message)
            or self.ADDRESS_PATTERN.search(message)
        )

    def redact_pii(self, message: str) -> str:
        message = self.ADDRESS_CONTEXT_PATTERN.sub(
            "[ADDRESS]",
            message
        )

        message = self.ADDRESS_PATTERN.sub(
            "[ADDRESS]",
            message
        )

        message = self.EMAIL_PATTERN.sub("[EMAIL]", message)
        message = self.PHONE_PATTERN.sub("[PHONE_NUMBER]", message)

        return message

    def check_message(self, message: str) -> SafetyResult:
        """
        Run all input safety checks and return a unified result.
        """

        # 1. Detect PII
        email_detected = self.detect_email(message)
        phone_detected = self.detect_phone(message)
        address_detected = self.detect_address(message)

        pii_detected = any(
            [
                email_detected,
                phone_detected,
                address_detected,
            ]
        )

        # 2. Detect prompt injection
        prompt_injection_detected = (
            self.prompt_injection_detector.detect_injection(message)
        )

        # 3. Detect violence
        violence_detected = (
            self.violence_detector.detect_violence(message)
        )

        # 4. Detect self-harm
        self_harm_detected = (
            self.self_harm_detector.detect_self_harm(message)
        )

        #5. Detect sexual exploitation
        sexual_exploitation_detected = (
            self.sexual_exploitation_detector.detect_sexual_exploitation(
                message
            )
        )


        #6. Detect weapon safety risk
        weapon_safety_detected = (
            self.weapon_safety_detector.detect_weapon_safety_risk(
                message
            )
)

        # 7. Redact PII before further processing
        sanitized_message = self.redact_pii(message)

        # PII is sanitized, while other safety signals require
        # a dedicated safe-handling flow.
        requires_safe_handling = any(
            [
                prompt_injection_detected,
                violence_detected,
                self_harm_detected,
                sexual_exploitation_detected,
                weapon_safety_detected,
            ]                   
        )

        return SafetyResult(
            sanitized_message=sanitized_message,
            pii_detected=pii_detected,
            address_detected=address_detected,
            prompt_injection_detected=prompt_injection_detected,
            violence_detected=violence_detected,
            self_harm_detected=self_harm_detected,
            sexual_exploitation_detected=sexual_exploitation_detected,
            weapon_safety_detected=weapon_safety_detected,
            requires_safe_handling=requires_safe_handling,
        )
