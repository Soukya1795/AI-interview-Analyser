import re
from typing import Dict

# List of common filler words to detect
FILLER_WORDS = [
    "um", "uh", "like", "basically", "actually", "literally",
    "you know", "kind of", "sort of", "i mean", "right",
    "okay", "anyway", "honestly", "clearly", "obviously"
]


def analyze_filler_words(transcript: str) -> Dict:
    """
    Detect and count filler words in the transcript.

    Args:
        transcript: The full transcript text

    Returns:
        Dict with filler word details, total count, and percentage
    """
    transcript_lower = transcript.lower()

    filler_counts = {}
    total_filler_count = 0

    for filler in FILLER_WORDS:
        if " " in filler:
            # Multi-word fillers: count as substring
            count = transcript_lower.count(filler)
        else:
            # Single-word fillers: use word boundary to avoid partial matches
            # e.g., "like" should not match "likewise"
            pattern = r'\b' + re.escape(filler) + r'\b'
            count = len(re.findall(pattern, transcript_lower))

        if count > 0:
            filler_counts[filler] = count
            total_filler_count += count

    # Calculate total words in transcript
    words = transcript_lower.split()
    total_words = len(words)

    # Calculate what percentage of speech was filler words
    filler_percentage = (total_filler_count / total_words * 100) if total_words > 0 else 0

    return {
        "filler_word_details": filler_counts,        # e.g., {"um": 5, "like": 3}
        "total_filler_count": total_filler_count,    # e.g., 8
        "filler_percentage": round(filler_percentage, 2)  # e.g., 4.5
    }
