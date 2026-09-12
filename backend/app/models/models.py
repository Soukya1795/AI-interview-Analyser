"""
Database Models
These classes define the tables in our database.
Each class = one table. Each attribute = one column.
"""

import datetime
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Text,
    DateTime,
    ForeignKey,
    JSON,
)
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    """
    Users table - stores account information.
    Each user can have many presentations.
    """

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationship: one user has many presentations
    presentations = relationship(
        "Presentation", back_populates="user", cascade="all, delete-orphan"
    )


class Presentation(Base):
    """
    Presentations table - stores uploaded presentation info.
    Each presentation belongs to one user and has one analysis result.
    """

    __tablename__ = "presentations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    audio_file = Column(String(500), nullable=False)  # Path to the audio file
    transcript = Column(Text, nullable=True)  # The speech-to-text result
    duration = Column(Float, nullable=True)  # Duration in seconds
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="presentations")
    analysis = relationship(
        "AnalysisResult",
        back_populates="presentation",
        cascade="all, delete-orphan",
        uselist=False,  # One-to-one: each presentation has ONE analysis
    )


class AnalysisResult(Base):
    """
    Analysis Results table - stores all the analysis data for a presentation.
    Each analysis belongs to one presentation.
    """

    __tablename__ = "analysis_results"

    id = Column(Integer, primary_key=True, index=True)
    presentation_id = Column(
        Integer,
        ForeignKey("presentations.id"),
        nullable=False,
        unique=True,  # One analysis per presentation
    )

    # Speaking speed
    total_words = Column(Integer, nullable=True)
    words_per_minute = Column(Float, nullable=True)

    # Filler words
    filler_word_count = Column(Integer, nullable=True)
    filler_word_details = Column(JSON, nullable=True)  # {"um": 5, "uh": 3, ...}

    # Repeated words
    repeated_words = Column(JSON, nullable=True)  # {"word": count, ...}

    # Pauses
    pause_count = Column(Integer, nullable=True)
    average_pause_duration = Column(Float, nullable=True)

    # Overall score and feedback
    communication_score = Column(Float, nullable=True)  # 0-100
    feedback = Column(Text, nullable=True)  # Personalized feedback text

    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationship
    presentation = relationship("Presentation", back_populates="analysis")
