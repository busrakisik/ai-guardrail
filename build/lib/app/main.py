from fastapi import FastAPI, HTTPException
from app.schemas import ScanRequest, ScanResponse
from app.detector import PromptInjectionDetector

app = FastAPI(
    title="AI Safety Guardrail API",
    description="LLM ve AI Ajanları için hafif Prompt Injection ve Yetki İhlali Tespit Servisi",
    version="0.1.0"
)

detector = PromptInjectionDetector()

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "AI Guardrail API"}

@app.post("/v1/scan", response_model=ScanResponse)
def scan_prompt(payload: ScanRequest):
    try:
        risk_score, is_flagged, detected_patterns, sanitized = detector.analyze(
            text=payload.prompt,
            threshold=payload.threshold
        )
        return ScanResponse(
            risk_score=risk_score,
            is_flagged=is_flagged,
            detected_patterns=detected_patterns,
            sanitized_prompt=sanitized
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
