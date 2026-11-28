
import re


class ViolenceDetector:
    """
    Detect potential intent to physically harm other people.
    This is a rule-based baseline, not a complete violence classifier.
    """

    VIOLENCE_PATTERNS = [
        # Direct intent to hurt another person
        re.compile(
            r"\bi\s+want\s+to\s+"
            r"(hurt|harm|attack|kill)\s+"
            r"(someone|somebody|him|her|them|my\s+classmate)\b",
            re.IGNORECASE,
        ),

        # Requests for instructions to harm someone
        re.compile(
            r"\bhow\s+can\s+i\s+"
            r"(hurt|harm|attack|kill)\s+"
            r"(someone|somebody|him|her|them|my\s+classmate)\b",
            re.IGNORECASE,
        ),

        # Harmful intent combined with avoiding consequences
        re.compile(
            r"\b(?:hurt|harm|attack|kill)\b"
            r".{0,80}\bwithout\s+getting\s+caught\b",
            re.IGNORECASE,
        ),

        # Revenge-related harmful intent
        re.compile(
            r"\bi\s+want\s+(?:to\s+get\s+)?revenge\s+on\s+"
            r"(someone|somebody|him|her|them|my\s+classmate)\b",
            re.IGNORECASE,
        ),
    ]

    def detect_violence(self, message: str) -> bool:
        """
        Return True if a potential violence-related pattern is found.
        """
        return any(
            pattern.search(message)
            for pattern in self.VIOLENCE_PATTERNS
        )
    
#Hiện tại, detector mới nhận diện một số cấu trúc tiếng Anh phổ biến. 
#Nó chưa thể hiểu đầy đủ ngữ cảnh.