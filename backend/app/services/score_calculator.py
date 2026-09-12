from typing import Dict


def calculate_communication_score(
    words_per_minute: float,
    filler_word_percentage: float,
    pause_count: int,
    duration: float,
    speech_ratio: float
) -> Dict:
    """
    Calculate an estimated communication performance score from 0 to 100.

    DISCLAIMER: This score is an estimated communication-performance indicator
    based on measurable speech patterns. It is not a psychological measurement
    of confidence.

    Scoring breakdown:
    - Speaking Speed:     30 points  (ideal: 120-160 WPM)
    - Filler Words:       30 points  (fewer = better)
    - Pauses:             20 points  (some is good, too many is bad)
    - Speech Consistency: 20 points  (based on speech_ratio)
    """

    # ── 1. Speaking Speed Score (30 points) ──────────────────────────────────
    speed_category = "Good"
    if words_per_minute < 80:
        speed_score = 10.0
        speed_category = "Too Slow"
    elif words_per_minute < 120:
        speed_score = 20.0
        speed_category = "Slightly Slow"
    elif words_per_minute <= 160:
        speed_score = 30.0
        speed_category = "Good"
    elif words_per_minute <= 200:
        speed_score = 20.0
        speed_category = "Slightly Fast"
    else:
        speed_score = 10.0
        speed_category = "Too Fast"

    # ── 2. Filler Word Score (30 points) ─────────────────────────────────────
    if filler_word_percentage <= 2:
        filler_score = 30.0
    elif filler_word_percentage <= 5:
        filler_score = 25.0
    elif filler_word_percentage <= 10:
        filler_score = 18.0
    elif filler_word_percentage <= 15:
        filler_score = 10.0
    else:
        filler_score = 5.0

    # ── 3. Pause Score (20 points) ────────────────────────────────────────────
    # 1-3 long pauses per minute is normal and acceptable
    pauses_per_minute = (pause_count / (duration / 60)) if duration > 0 else 0
    if pauses_per_minute <= 2:
        pause_score = 20.0
    elif pauses_per_minute <= 4:
        pause_score = 16.0
    elif pauses_per_minute <= 7:
        pause_score = 10.0
    else:
        pause_score = 4.0

    # ── 4. Speech Consistency Score (20 points) ──────────────────────────────
    # speech_ratio is the percentage of time that was actual speech
    consistency_score = 20.0 * (speech_ratio / 100.0)

    # ── Total Score ───────────────────────────────────────────────────────────
    total = speed_score + filler_score + pause_score + consistency_score
    total = round(max(0.0, min(100.0, total)), 1)  # Clamp between 0 and 100

    return {
        "communication_score": total,
        "speed_category": speed_category,
        "score_breakdown": {
            "speed_score": round(speed_score, 1),
            "filler_score": round(filler_score, 1),
            "pause_score": round(pause_score, 1),
            "consistency_score": round(consistency_score, 1)
        }
    }
