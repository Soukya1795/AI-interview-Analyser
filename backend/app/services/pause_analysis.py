import librosa
import numpy as np
from typing import Dict


def analyze_pauses(audio_file_path: str, duration: float) -> Dict:
    """
    Detect and analyze long pauses in the audio file.

    A "long pause" is defined as silence lasting 1 second or more.

    Args:
        audio_file_path: Path to the audio file
        duration: Total audio duration in seconds

    Returns:
        Dict with pause count, average duration, and speech ratio
    """
    try:
        # Load audio file
        y, sr = librosa.load(audio_file_path, sr=None, mono=True)

        # Split audio into non-silent sections
        # top_db=30 means anything 30dB below peak is considered silence
        intervals = librosa.effects.split(y, top_db=30)

        # Detect pauses between speech segments
        long_pauses = []
        for i in range(1, len(intervals)):
            # End of previous speech segment
            pause_start_sample = intervals[i - 1][1]
            # Start of next speech segment
            pause_end_sample = intervals[i][0]

            # Convert samples to seconds
            pause_start = pause_start_sample / sr
            pause_end = pause_end_sample / sr
            pause_duration = pause_end - pause_start

            # Only count pauses longer than 1 second
            if pause_duration >= 1.0:
                long_pauses.append(pause_duration)

        pause_count = len(long_pauses)
        avg_pause_duration = float(np.mean(long_pauses)) if long_pauses else 0.0
        total_pause_time = sum(long_pauses)

        # Calculate how much of the total time was actual speech
        speech_time = max(0, duration - total_pause_time)
        speech_ratio = (speech_time / duration * 100) if duration > 0 else 100.0

        return {
            "pause_count": pause_count,
            "average_pause_duration": round(avg_pause_duration, 2),
            "total_pause_time": round(total_pause_time, 2),
            "speech_ratio": round(speech_ratio, 2)
        }

    except Exception as e:
        print(f"⚠️ Pause analysis error: {e}")
        # Return safe defaults if analysis fails
        return {
            "pause_count": 0,
            "average_pause_duration": 0.0,
            "total_pause_time": 0.0,
            "speech_ratio": 100.0
        }
