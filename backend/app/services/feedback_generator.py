from typing import Dict, List


def generate_feedback(
    words_per_minute: float,
    speed_category: str,
    filler_word_count: int,
    filler_word_percentage: float,
    filler_word_details: Dict,
    pause_count: int,
    communication_score: float,
    duration: float
) -> Dict:
    """
    Generate personalized, actionable feedback based on the analysis results.

    Returns a dict with: overall summary, strengths, areas for improvement,
    and actionable suggestions.
    """
    strengths = []
    improvements = []
    suggestions = []

    # ── Speaking Speed Feedback ───────────────────────────────────────────────
    if speed_category == "Good":
        strengths.append("Your speaking speed is excellent and easy for your audience to follow.")
    elif speed_category == "Slightly Slow":
        improvements.append("Your speaking speed is slightly slow, which may reduce audience engagement.")
        suggestions.append(
            "Try to speak a bit faster — aim for 130-150 words per minute to keep your audience engaged."
        )
    elif speed_category == "Too Slow":
        improvements.append("Your speaking speed is too slow, which may cause the audience to lose attention.")
        suggestions.append(
            "Practice speaking faster. Record yourself and aim for 120-160 words per minute."
        )
    elif speed_category == "Slightly Fast":
        improvements.append("You are speaking a bit too fast, which can make it hard to follow.")
        suggestions.append(
            "Slow down slightly. Aim for 120-160 WPM. Fast speech makes it harder for "
            "the audience to absorb information."
        )
    elif speed_category == "Too Fast":
        improvements.append("Your speaking speed is too fast — the audience may struggle to keep up.")
        suggestions.append(
            "Practice pausing between key points. Slow down to 120-160 WPM for clear communication."
        )

    # ── Filler Word Feedback ──────────────────────────────────────────────────
    if filler_word_percentage < 2:
        strengths.append(
            "Excellent! You used very few filler words. Your speech sounds polished and professional."
        )
    elif filler_word_percentage < 5:
        strengths.append("Good job! Your filler word usage is at an acceptable level.")
        suggestions.append(
            "To improve further, replace filler words like 'um' and 'uh' with a brief, intentional pause."
        )
    elif filler_word_percentage < 10:
        improvements.append(
            f"You used filler words {filler_word_count} times "
            f"({filler_word_percentage:.1f}% of your speech)."
        )
        if filler_word_details:
            most_used = max(filler_word_details, key=filler_word_details.get)
            suggestions.append(
                f"Your most frequent filler word is '{most_used}'. "
                "Try replacing it with a short pause — silence is a powerful tool!"
            )
    else:
        improvements.append(
            f"High filler word usage detected: {filler_word_count} times "
            f"({filler_word_percentage:.1f}% of your speech). This can distract your audience."
        )
        if filler_word_details:
            most_used = max(filler_word_details, key=filler_word_details.get)
            suggestions.append(
                f"Focus on reducing '{most_used}' — your most used filler word. "
                "Practice pausing instead of using filler words."
            )
        suggestions.append(
            "Record yourself daily and listen back. "
            "Awareness of filler word habits is the first step to eliminating them."
        )

    # ── Pause Feedback ────────────────────────────────────────────────────────
    pauses_per_minute = (pause_count / (duration / 60)) if duration > 0 else 0
    if pauses_per_minute <= 2:
        strengths.append("Great use of pauses — your speech flows naturally and confidently.")
    elif pauses_per_minute <= 5:
        improvements.append("You have a moderate number of long pauses in your presentation.")
        suggestions.append(
            "Some pauses are good for emphasis, but try to reduce very long pauses "
            "by practicing your content more thoroughly."
        )
    else:
        improvements.append(
            f"You had {pause_count} long pauses — this may indicate hesitation or "
            "uncertainty about the material."
        )
        suggestions.append(
            "Practice your presentation multiple times until the content feels natural. "
            "Familiarity with your material will reduce unnecessary pauses."
        )

    # ── Overall Summary ───────────────────────────────────────────────────────
    if communication_score >= 85:
        overall = (
            "Outstanding! You delivered a strong, confident, and well-paced presentation. "
            "Keep up the excellent work!"
        )
    elif communication_score >= 70:
        overall = (
            "Good job! You have a solid foundation. Focus on the improvement areas above "
            "to take your presentations to the next level."
        )
    elif communication_score >= 55:
        overall = (
            "You are making progress! With regular practice and attention to the "
            "suggestions above, you will improve significantly."
        )
    else:
        overall = (
            "Everyone starts somewhere — do not be discouraged! "
            "Focus on one improvement area at a time and practice regularly. "
            "Consistency is the key to becoming a great speaker."
        )

    return {
        "overall": overall,
        "strengths": strengths,
        "improvements": improvements,
        "suggestions": suggestions,
        "disclaimer": (
            "This score is an estimated communication-performance indicator based on "
            "measurable speech patterns. It is not a psychological measurement of confidence."
        )
    }
