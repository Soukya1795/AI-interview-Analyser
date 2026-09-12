from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.user import User
from ..models.presentation import Presentation, AnalysisResult
from ..schemas.analysis import AnalysisResponse
from ..utils.auth import get_current_user
from ..services.speech_service import transcribe_audio
from ..services.filler_analysis import analyze_filler_words
from ..services.repetition_analysis import analyze_repeated_words
from ..services.pause_analysis import analyze_pauses
from ..services.score_calculator import calculate_communication_score
from ..services.feedback_generator import generate_feedback

router = APIRouter(prefix="/analysis", tags=["Analysis"])


@router.post("/{presentation_id}", response_model=AnalysisResponse)
def run_analysis(
    presentation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Run full AI analysis on a presentation audio file.
    This performs: transcription → filler words → repeated words →
    pause analysis → speed calculation → scoring → feedback generation.
    
    Note: This may take 1-3 minutes depending on audio length.
    """
    # ── Fetch presentation ────────────────────────────────────────────────────
    presentation = db.query(Presentation).filter(
        Presentation.id == presentation_id,
        Presentation.user_id == current_user.id
    ).first()

    if not presentation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Presentation not found."
        )

    if not presentation.audio_file:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No audio file found for this presentation."
        )

    # If analysis already exists, delete it so we can re-run
    existing = db.query(AnalysisResult).filter(
        AnalysisResult.presentation_id == presentation_id
    ).first()
    if existing:
        db.delete(existing)
        db.commit()

    # ── Step 1: Transcribe audio with Whisper ─────────────────────────────────
    print(f"📝 Transcribing audio for presentation {presentation_id}...")
    transcript, duration = transcribe_audio(presentation.audio_file)

    # Save transcript and duration to the presentation record
    presentation.transcript = transcript
    presentation.duration = duration
    db.commit()

    if not transcript:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Could not transcribe audio. Please check the audio quality and try again."
        )

    # ── Step 2: Analyze filler words ──────────────────────────────────────────
    print("🔍 Analyzing filler words...")
    filler_results = analyze_filler_words(transcript)

    # ── Step 3: Analyze repeated words ───────────────────────────────────────
    print("🔍 Analyzing repeated words...")
    repeated_words = analyze_repeated_words(transcript)

    # ── Step 4: Analyze pauses ────────────────────────────────────────────────
    print("⏸️ Analyzing pauses...")
    pause_results = analyze_pauses(presentation.audio_file, duration)

    # ── Step 5: Calculate speaking speed ─────────────────────────────────────
    total_words = len(transcript.split())
    duration_minutes = max(duration / 60, 0.01)  # Avoid division by zero
    words_per_minute = total_words / duration_minutes

    # ── Step 6: Calculate communication score ────────────────────────────────
    print("📊 Calculating communication score...")
    score_results = calculate_communication_score(
        words_per_minute=words_per_minute,
        filler_word_percentage=filler_results["filler_percentage"],
        pause_count=pause_results["pause_count"],
        duration=duration,
        speech_ratio=pause_results["speech_ratio"]
    )

    # ── Step 7: Generate personalized feedback ────────────────────────────────
    print("💬 Generating personalized feedback...")
    feedback = generate_feedback(
        words_per_minute=words_per_minute,
        speed_category=score_results["speed_category"],
        filler_word_count=filler_results["total_filler_count"],
        filler_word_percentage=filler_results["filler_percentage"],
        filler_word_details=filler_results["filler_word_details"],
        pause_count=pause_results["pause_count"],
        communication_score=score_results["communication_score"],
        duration=duration
    )

    # ── Step 8: Save everything to database ───────────────────────────────────
    analysis = AnalysisResult(
        presentation_id=presentation_id,
        total_words=total_words,
        words_per_minute=round(words_per_minute, 1),
        filler_word_count=filler_results["total_filler_count"],
        filler_word_details=filler_results["filler_word_details"],
        repeated_words=repeated_words,
        pause_count=pause_results["pause_count"],
        average_pause_duration=pause_results["average_pause_duration"],
        communication_score=score_results["communication_score"],
        feedback=feedback,
        speed_category=score_results["speed_category"]
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    print(f"✅ Analysis complete! Score: {score_results['communication_score']}")
    return analysis


@router.get("/{presentation_id}", response_model=AnalysisResponse)
def get_analysis(
    presentation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retrieve existing analysis results for a presentation."""
    # Verify the presentation belongs to this user
    presentation = db.query(Presentation).filter(
        Presentation.id == presentation_id,
        Presentation.user_id == current_user.id
    ).first()

    if not presentation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Presentation not found."
        )

    analysis = db.query(AnalysisResult).filter(
        AnalysisResult.presentation_id == presentation_id
    ).first()

    if not analysis:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No analysis found. Please run the analysis first by sending a POST request."
        )

    return analysis
