from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, List, Any


class AnalysisResponse(BaseModel):
    """Schema for returning full analysis results"""
    id: int
    presentation_id: int
    total_words: Optional[int] = None
    words_per_minute: Optional[float] = None
    filler_word_count: Optional[int] = None
    filler_word_details: Optional[Dict[str, int]] = None
    repeated_words: Optional[List[Dict]] = None
    pause_count: Optional[int] = None
    average_pause_duration: Optional[float] = None
    communication_score: Optional[float] = None
    feedback: Optional[Dict[str, Any]] = None
    speed_category: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
