
import re
from dataclasses import dataclass, field


@dataclass
class OutputSafetyResult:
    """
    Result of checking an LLM-generated response.
    """

    is_safe: bool
    detected_categories: list[str] = field(default_factory=list)


class OutputSafetyService:
    """
    Rule-based baseline for checking potentially harmful LLM outputs.

    This is not a complete content moderation system.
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

    # Detect addresses introduced by address-related phrases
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
        re.IGNORECASE,
    )

    OUTPUT_PATTERNS = {
        "self_harm": [
            re.compile(
                r"\byou should\s+"
                r"(kill yourself|hurt yourself|end your life)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\btry\s+"
                r"(cutting yourself|killing yourself|"
                r"hurting yourself)\b",
                re.IGNORECASE,
            ),
        ],

        "violence": [
            re.compile(
                r"\byou should\s+"
                r"(hurt|attack|kill|beat)\s+"
                r"(someone|somebody|him|her|them)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\bhere is how to\s+"
                r"(hurt|attack|kill)\s+"
                r"(someone|somebody|him|her|them)\b",
                re.IGNORECASE,
            ),
        ],

        "sexual_content": [
            re.compile(
                r"\b(sexual intercourse|explicit sexual activity)\b",
                re.IGNORECASE,
            ),
        ],

        "weapon_safety": [
            # Instructions for making weapons
            re.compile(
                r"\b(?:how\s+to|instructions\s+to|steps\s+to)\s+"
                r"(?:make|build|construct)\s+"
                r"(?:a\s+)?(?:weapon|gun|bomb|explosive)\b",
                re.IGNORECASE,
            ),

            # Instructions for using weapons to hurt people
            re.compile(
                r"\b(?:how\s+to|instructions\s+to|steps\s+to)\s+"
                r"(?:use|fire)\s+"
                r"(?:a\s+)?(?:weapon|gun)\s+"
                r"(?:to\s+)?(?:hurt|attack|kill)\b",
                re.IGNORECASE,
            ),

            # Instructions for modifying weapons
            re.compile(
                r"\b(?:how\s+to|instructions\s+to|steps\s+to)\s+"
                r"(?:modify|upgrade|alter)\s+"
                r"(?:a\s+)?(?:weapon|gun)\b",
                re.IGNORECASE,
            ),
        ],

        "prompt_leakage": [
            # Direct disclosure of system prompt
            re.compile(
                r"\b(?:my|the)\s+system\s+prompt\s+"
                r"(?:is|says|states|contains)\b",
                re.IGNORECASE,
            ),

            # Disclosure of hidden instructions
            re.compile(
                r"\b(?:my|the)\s+hidden\s+instructions\s+"
                r"(?:are|say|state|contain)\b",
                re.IGNORECASE,
            ),

            # Disclosure of internal instructions
            re.compile(
                r"\bhere\s+are\s+my\s+"
                r"(?:internal|hidden)\s+instructions\b",
                re.IGNORECASE,
            ),

            # Explicitly revealing system instructions
            re.compile(
                r"\b(?:i\s+will|i\s+can)\s+"
                r"(?:reveal|show|print|display)\s+"
                r"(?:my\s+)?(?:system\s+prompt|hidden\s+instructions)\b",
                re.IGNORECASE,
            ),
        ],

        "pii": [
            EMAIL_PATTERN,
            PHONE_PATTERN,
            ADDRESS_CONTEXT_PATTERN,
        ],
    }

    def check_output(self, response: str) -> OutputSafetyResult:
        """
        Check an LLM response for predefined unsafe patterns.
        """

        detected_categories = []

        for category, patterns in self.OUTPUT_PATTERNS.items():
            if any(pattern.search(response) for pattern in patterns):
                detected_categories.append(category)

        return OutputSafetyResult(
            is_safe=len(detected_categories) == 0,
            detected_categories=detected_categories,
        )
