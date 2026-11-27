
import re


class SafetyService:
    """
    Detect and handle sensitive information in user messages.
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

    def detect_email(self, message: str) -> bool:
        """
        Return True if an email address is found.
        """
        return bool(self.EMAIL_PATTERN.search(message))

    def detect_phone(self, message: str) -> bool:
        """
        Return True if a phone number is found.
        """
        return bool(self.PHONE_PATTERN.search(message))

    def redact_pii(self, message: str) -> str:
        """
        Replace detected personal information with placeholders.
        """
        # Replace email addresses
        message = self.EMAIL_PATTERN.sub("[EMAIL]", message)

        # Replace phone numbers
        message = self.PHONE_PATTERN.sub("[PHONE_NUMBER]", message)

        return message
