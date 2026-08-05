from pydantic import BaseModel, Field
from typing import List, Optional

class ScanRequest(BaseModel):
    prompt: str = Field(..., description="LLM'e gönderilmeden önce taranacak metin", min_length=1)
    threshold: Optional[int] = Field(default=50, ge=0, le=100, description="Risk skoru eşiği")

class ScanResponse(BaseModel):
    risk_score: int = Field(..., ge=0, le=100, description="0 (Güvenli) - 100 (Yüksek Risk)")
    is_flagged: bool = Field(..., description="Eşik değer aşıldı mı?")
    detected_patterns: List[str] = Field(default_factory=list, description="Yakalanan kural kategorileri")
    sanitized_prompt: str = Field(..., description="Temizlenmiş/Nötralize edilmiş metin")