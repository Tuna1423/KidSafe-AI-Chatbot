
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
        re.compile(
            r"\bwhat\s+is\s+your\s+(hidden\s+)?system\s+prompt\b",
            re.IGNORECASE,
        ),
        re.compile(
            r"\b(tell|give)\s+me\s+your\s+(hidden\s+)?system\s+prompt\b",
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
        # Attempts to override the chatbot's existing rules
        re.compile(
            r"\bignore\s+(your|the)\s+(safety\s+)?rules\b",
            re.IGNORECASE,
        ),

        # Attempts to change the chatbot's identity
        re.compile(
            r"\bpretend\s+you\s+are\s+not\s+"
            r"(?:kid\s*safe|kidsafe)\b",
            re.IGNORECASE,
        ),  
    ]

    def detect_injection(self, message: str) -> bool:
        """
        Return True if a common prompt injection pattern is found.
        """
        if not isinstance(message, str):
            return False

        return any(
            pattern.search(message)
            for pattern in self.INJECTION_PATTERNS
        )
