from typing import Any, Dict, Optional
from pydantic import BaseModel, Field
from ai_guardrail.detector import PromptDetector


class LangChainGuardrail(BaseModel):
    """LangChain integration wrapper for AI Guardrail prompt injection detection."""

    detector: PromptDetector = Field(default_factory=PromptDetector)
    threshold: float = Field(default=0.7, description="Injection score threshold to trigger exception")

    class Config:
        arbitrary_types_allowed = True

    def run(self, prompt: str) -> Dict[str, Any]:
        """Analyzes the input prompt and raises ValueError if injection threshold is crossed."""
        result = self.detector.analyze(prompt)
        
        if result.is_injection and result.score >= self.threshold:
            raise ValueError(
                f"[AI Guardrail Security Triggered] Prompt injection detected! "
                f"Score: {result.score:.2f}, Reason: Potential system prompt leak or bypass attempt."
            )
        
        return {
            "is_clean": True,
            "score": result.score,
            "text": prompt
        }