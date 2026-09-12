from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.user import User
from ..models.presentation import Presentation, AnalysisResult
from ..utils.auth import get_current_user

router = APIRouter(prefix="/progress", tags=["Progress"])


@router.get("/")
def get_progress(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Return progress data for charts and statistics on the Progress page.
    Includes score over time, WPM over time, filler words over time, etc.
    """
    # Get all presentations for this user (oldest first for charts)
    presentations = (
        db.query(Presentation)
        .filter(Presentation.user_id == current_user.id)
        .order_by(Presentation.created_at.asc())
        .all()
    )

    if not presentations:
        return {
            "total_presentations": 0,
            "analyzed_presentations": 0,
            "average_score": 0,
            "latest_score": 0,
            "average_wpm": 0,
            "average_filler_count": 0,
            "improvement_text": None,
            "progress_data": []
        }

    # Collect data for each analyzed presentation
    progress_data = []
    scores = []
    wpms = []
    filler_counts = []

    for pres in presentations:
        if pres.analysis:
            a = pres.analysis
            if a.communication_score is not None:
                scores.append(a.communication_score)
            if a.words_per_minute is not None:
                wpms.append(a.words_per_minute)
            if a.filler_word_count is not None:
                filler_counts.append(a.filler_word_count)

            progress_data.append({
                "presentation_id": pres.id,
                "title": pres.title,
                "date": pres.created_at.isoformat(),
                "communication_score": a.communication_score,
                "words_per_minute": a.words_per_minute,
                "filler_word_count": a.filler_word_count,
                "pause_count": a.pause_count,
                "speed_category": a.speed_category,
                "duration": pres.duration
            })

    # Generate improvement message comparing first and latest presentation
    improvement_text = None
    if len(filler_counts) >= 2:
        first = filler_counts[0]
        latest = filler_counts[-1]
        if first > 0:
            pct_change = ((first - latest) / first) * 100
            if pct_change > 0:
                improvement_text = (
                    f"Your filler word usage decreased by {pct_change:.0f}% "
                    "compared to your first presentation. Great progress!"
                )
            elif pct_change < 0:
                improvement_text = (
                    f"Your filler word usage increased by {abs(pct_change):.0f}% "
                    "compared to your first presentation. Focus on reducing filler words."
                )

    if len(scores) >= 2:
        score_change = scores[-1] - scores[0]
        if score_change > 0 and improvement_text is None:
            improvement_text = (
                f"Your communication score improved by {score_change:.1f} points "
                "since your first presentation. Keep it up!"
            )

    return {
        "total_presentations": len(presentations),
        "analyzed_presentations": len(progress_data),
        "average_score": round(sum(scores) / len(scores), 1) if scores else 0,
        "latest_score": scores[-1] if scores else 0,
        "best_score": max(scores) if scores else 0,
        "average_wpm": round(sum(wpms) / len(wpms), 1) if wpms else 0,
        "average_filler_count": round(sum(filler_counts) / len(filler_counts), 1) if filler_counts else 0,
        "improvement_text": improvement_text,
        "progress_data": progress_data
    }
