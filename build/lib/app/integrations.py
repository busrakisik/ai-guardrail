from app.detector import PromptInjectionDetector
from typing import Dict, Any

class LangChainSecurityGuardrail:
    """
    LangChain veya Ajan akışlarında giren prompt'ları denetleyen ve temizleyen güvenlik bileşeni.
    """
    def __init__(self, threshold: int = 50, redact_on_fail: bool = True):
        self.detector = PromptInjectionDetector()
        self.threshold = threshold
        self.redact_on_fail = redact_on_fail

    def run(self, prompt: str) -> Dict[str, Any]:
        risk_score, is_flagged, patterns, sanitized = self.detector.analyze(
            text=prompt,
            threshold=self.threshold
        )
        
        if is_flagged and not self.redact_on_fail:
            raise ValueError(f"Security Risk Detected! Score: {risk_score}, Patterns: {patterns}")

        return {
            "output_prompt": sanitized if is_flagged else prompt,
            "risk_score": risk_score,
            "is_flagged": is_flagged,
            "detected_patterns": patterns
        }
