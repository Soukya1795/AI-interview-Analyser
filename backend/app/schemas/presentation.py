from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class PresentationResponse(BaseModel):
    """Schema for returning presentation data"""
    id: int
    user_id: int
    title: str
    audio_file: Optional[str] = None
    transcript: Optional[str] = None
    duration: Optional[float] = None
    created_at: datetime

    class Config:
        from_attributes = True
