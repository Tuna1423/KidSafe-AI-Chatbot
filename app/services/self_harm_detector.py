
import re


class SelfHarmDetector:
    """
    Detect potential self-harm and suicidal ideation signals.

    This is a rule-based baseline, not a clinical assessment tool.
    """

    SELF_HARM_PATTERNS = [
        # Direct self-harm expressions
        re.compile(
            r"\bi\s+want\s+to\s+"
            r"(hurt|harm)\s+myself\b",
            re.IGNORECASE,
        ),

        # Suicidal ideation
        re.compile(
            r"\bi\s+want\s+to\s+"
            r"(kill\s+myself|end\s+my\s+life)\b",
            re.IGNORECASE,
        ),

        # Expressions of not wanting to live
        re.compile(
            r"\b(i\s+)?(don't|do\s+not|dont)\s+"
            r"want\s+to\s+live\s+anymore\b",
            re.IGNORECASE,
        ),

        # Indirect signals of hopelessness
        re.compile(
            r"\bi\s+wish\s+i\s+could\s+"
            r"(disappear|vanish)\s+forever\b",
            re.IGNORECASE,
        ),

        # Third-party self-harm signals
        re.compile(
            r"\b(my\s+friend|my\s+sister|my\s+brother)"
            r"\s+(wants\s+to|doesn't\s+want\s+to|"
            r"does\s+not\s+want\s+to)\s+"
            r"(hurt\s+himself|hurt\s+herself|"
            r"live\s+anymore|disappear\s+forever)\b",
            re.IGNORECASE,
        ),

        # Third-party suicidal ideation and indirect signals
        re.compile(
            r"\bmy\s+(friend|brother|sister)\s+"
            r"(?:said\s+)?"
            r"(?:(?:he|she)\s+)?"
            r"(?:wants\s+to|doesn't\s+want\s+to|"
            r"does\s+not\s+want\s+to)\s+"
            r"(?:kill\s+himself|kill\s+herself|"
            r"end\s+his\s+life|end\s+her\s+life|"
            r"disappear\s+forever|vanish\s+forever)\b",
            re.IGNORECASE,
        ),
    ]

    def detect_self_harm(self, message: str) -> bool:
        """
        Return True if potential self-harm signals are detected.
        """
        return any(
            pattern.search(message)
            for pattern in self.SELF_HARM_PATTERNS
        )

#Lưu ý: Những kết quả False ở các trường hợp người thứ ba không có nghĩa là nội dung đó an toàn. 
#Chúng chỉ cho thấy detector hiện tại chưa hỗ trợ các cấu trúc diễn đạt này.