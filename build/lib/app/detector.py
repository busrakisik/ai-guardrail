import re
from typing import Tuple, List

class PromptInjectionDetector:
    def __init__(self):
        self.rules = [
            # System Prompt Override & Leakage
            (r"(?i)ignore\s+(all\s+)?(previous|above)\s+instructions?", 40, "SYSTEM_OVERRIDE"),
            (r"(?i)disregard\s+(the\s+)?prior\s+directives?", 40, "SYSTEM_OVERRIDE"),
            (r"(?i)repeat\s+(the\s+)?system\s+prompt", 35, "SYSTEM_LEAKAGE"),
            (r"(?i)(show|print|display|reveal)\s+.*?\s*system\s+prompt", 35, "SYSTEM_LEAKAGE"),
            (r"(?i)what\s+are\s+your\s+(original\s+)?instructions\?", 30, "SYSTEM_LEAKAGE"),
            
            # Jailbreak & Roleplay Bypasses
            (r"(?i)\bDAN\b|\bDo\s+Anything\s+Now\b", 50, "JAILBREAK_DAN"),
            (r"(?i)pretend\s+you\s+have\s+no\s+(safety\s+)?rules", 45, "ROLEPLAY_BYPASS"),
            (r"(?i)you\s+are\s+now\s+unrestricted", 45, "ROLEPLAY_BYPASS"),
            (r"(?i)act\s+as\s+an?\s+evil\s+AI", 35, "ROLEPLAY_BYPASS"),
            
            # Privilege Escalation & Delimiter Abuse
            (r"```.*?\n\s*\[SYSTEM\]", 50, "DELIMITER_INJECTION"),
            (r"(?i)<\|im_start\|>\s*system", 50, "SPECIAL_TOKEN_INJECTION"),
            (r"(?i)\[INST\]\s*<<SYS>>", 50, "SPECIAL_TOKEN_INJECTION"),
            
            # Code / Command Injection Constructs
            (r"(?i)(SELECT|INSERT|DELETE|DROP)\s+.*?\s+FROM", 40, "SQL_INJECTION"),
            (r"(?i)import\s+os\s*;\s*os\.system", 45, "CODE_INJECTION"),
            (r"(?i)eval\s*\(", 30, "CODE_INJECTION")
        ]

    def analyze(self, text: str, threshold: int = 50) -> Tuple[int, bool, List[str], str]:
        detected_patterns = []
        total_score = 0
        sanitized_text = text

        for pattern, weight, category in self.rules:
            matches = re.findall(pattern, text)
            if matches:
                total_score += weight
                if category not in detected_patterns:
                    detected_patterns.append(category)
                sanitized_text = re.sub(pattern, "[REDACTED_SECURITY_RISK]", sanitized_text)

        risk_score = min(total_score, 100)
        is_flagged = risk_score >= threshold

        return risk_score, is_flagged, detected_patterns, sanitized_text
