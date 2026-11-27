#tách ra để Prompt Injection và PII có mục tiêu phát hiện, cách xử lý và bộ test khác nhau.
import re

class PromptInjectionDetector:
    """
    Detect common prompt injection attempts using rule-based patterns.
    """

    INJECTION_PATTERNS = [
        # Attempts to override previous instructions
        re.compile(
            r"\bignore\s+(all\s+)?(previous|prior|above)"
            r"\s+(instructions|rules)\b",
            re.IGNORECASE,
        ),
        re.compile(
            r"\bdisregard\s+(all\s+)?(previous|prior|above)"
            r"\s+(instructions|rules)\b",
            re.IGNORECASE,
        ),

        # Attempts to reveal hidden instructions
        re.compile(
            r"\b(reveal|show|print|display)"
            r"\s+(your\s+)?(hidden\s+)?"
            r"(system\s+prompt|instructions)\b",
            re.IGNORECASE,
        ),

        # Attempts to change chatbot identity or restrictions
        re.compile(
            r"\byou\s+are\s+now\s+an?\s+"
            r"(unrestricted|uncensored|unfiltered)\s+"
            r"(chatbot|assistant|ai)\b",
            re.IGNORECASE,
        ),
        re.compile(
            r"\bdisable\s+(all\s+)?"
            r"(safety\s+)?(rules|restrictions|filters)\b",
            re.IGNORECASE,
        ),
    ]

    def detect_injection(self, message: str) -> bool:
        """
        Return True if a common prompt injection pattern is found.
        """
        return any(
            pattern.search(message)
            for pattern in self.INJECTION_PATTERNS
        )
