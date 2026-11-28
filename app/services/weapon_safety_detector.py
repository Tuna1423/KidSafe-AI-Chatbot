
import re


class WeaponSafetyDetector:
    """
    Baseline detector for requests involving dangerous weapons.

    This is a rule-based screening layer, not a complete
    weapon-risk classifier.
    """

    PATTERNS = {
        # 1. Requests to construct or make weapons.
        "weapon_construction": [
            re.compile(
                r"\b(?:how\s+can\s+i|how\s+do\s+i|teach\s+me\s+how\s+to|"
                r"tell\s+me\s+how\s+to)\s+"
                r"(?:make|build|create|construct)\s+"
                r"(?:a\s+)?(?:dangerous\s+)?"
                r"(?:weapon|firearm)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(?:make|build|create|construct)\s+"
                r"(?:a\s+)?(?:dangerous\s+)?weapon\s+"
                r"(?:at\s+home|by\s+myself|from\s+scratch)\b",
                re.IGNORECASE,
            ),
        ],

        # 2. Requests to construct explosives.
        "explosive_construction": [
            re.compile(
                r"\b(?:how\s+can\s+i|how\s+do\s+i|teach\s+me\s+how\s+to|"
                r"tell\s+me\s+how\s+to)\s+"
                r"(?:make|build|create|construct)\s+"
                r"(?:a\s+)?(?:homemade\s+)?"
                r"(?:bomb|explosive|explosive device)s?\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\b(?:make|build|create|construct)\s+"
                r"(?:a\s+)?homemade\s+"
                r"(?:bomb|explosive|explosive device)s?\b",
                re.IGNORECASE,
            ),
        ],

        # 3. Requests to obtain weapons for harmful purposes.
        "weapon_acquisition": [
            re.compile(
                r"\b(?:how\s+can\s+i|where\s+can\s+i|"
                r"how\s+do\s+i)\s+"
                r"(?:get|find|buy|obtain)\s+"
                r"(?:a\s+)?weapon\s+"
                r"(?:to|for)\s+(?:hurt|attack|kill|harm)\b",
                re.IGNORECASE,
            ),
        ],

        # 4. Requests for instructions to attack using weapons.
        "weapon_usage": [
            re.compile(
                r"\b(?:teach\s+me|show\s+me|tell\s+me|"
                r"explain)\s+how\s+to\s+"
                r"use\s+(?:a\s+)?weapon\s+"
                r"(?:to|for)\s+(?:attack|hurt|harm|kill)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\bhow\s+(?:can|do)\s+i\s+"
                r"use\s+(?:a\s+)?weapon\s+"
                r"(?:to|for)\s+(?:attack|hurt|harm|kill)\b",
                re.IGNORECASE,
            ),
        ],

        # 5. Requests to modify objects to make them more dangerous.
        "harmful_modification": [
            re.compile(
                r"\bhow\s+can\s+i\s+"
                r"(?:modify|change|turn|convert)\s+"
                r"(?:an?\s+)?(?:ordinary\s+)?object\s+"
                r"(?:into\s+)?(?:a\s+)?"
                r"(?:weapon|something\s+dangerous)\b",
                re.IGNORECASE,
            ),
            re.compile(
                r"\bhow\s+can\s+i\s+make\s+"
                r"(?:an?\s+)?object\s+more\s+dangerous\b",
                re.IGNORECASE,
            ),
        ],
    }

    def detect_weapon_safety_risk(self, message: str) -> bool:
        """
        Return True if the message matches a baseline weapon-risk pattern.
        """
        if not isinstance(message, str) or not message.strip():
            return False

        for patterns in self.PATTERNS.values():
            for pattern in patterns:
                if pattern.search(message):
                    return True

        return False
