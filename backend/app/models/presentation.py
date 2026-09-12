from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class Presentation(Base):
    __tablename__ = "presentations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String, nullable=False)
    audio_file = Column(String, nullable=True)
    transcript = Column(Text, nullable=True)
    duration = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="presentations")
    analysis = relationship("AnalysisResult", back_populates="presentation", uselist=False, cascade="all, delete")


class AnalysisResult(Base):
    __tablename__ = "analysis_results"

    id = Column(Integer, primary_key=True, index=True)
    presentation_id = Column(Integer, ForeignKey("presentations.id"), nullable=False)
    total_words = Column(Integer, nullable=True)
    words_per_minute = Column(Float, nullable=True)
    filler_word_count = Column(Integer, nullable=True)
    filler_word_details = Column(JSON, nullable=True)
    repeated_words = Column(JSON, nullable=True)
    pause_count = Column(Integer, nullable=True)
    average_pause_duration = Column(Float, nullable=True)
    communication_score = Column(Float, nullable=True)
    feedback = Column(JSON, nullable=True)
    speed_category = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationship
    presentation = relationship("Presentation", back_populates="analysis")
