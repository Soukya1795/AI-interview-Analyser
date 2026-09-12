import whisper
import librosa
import numpy as np
from typing import Tuple

# Global model variable — loaded once and reused
_whisper_model = None


def get_whisper_model():
    """Load Whisper model once and cache it for reuse."""
    global _whisper_model
    if _whisper_model is None:
        print("🔄 Loading Whisper AI model... (first time takes about 1 minute)")
        _whisper_model = whisper.load_model("base")
        print("✅ Whisper model loaded and ready!")
    return _whisper_model


def transcribe_audio(audio_file_path: str) -> Tuple[str, float]:
    """
    Transcribe an audio file to text using OpenAI Whisper.

    Args:
        audio_file_path: Path to the audio file

    Returns:
        Tuple of (transcript_text, duration_in_seconds)
    """
    # Step 1: Get audio duration using librosa
    try:
        y, sr = librosa.load(audio_file_path, sr=None, mono=True)
        duration = float(librosa.get_duration(y=y, sr=sr))
    except Exception as e:
        print(f"⚠️ Could not get duration with librosa: {e}")
        duration = 0.0

    # Step 2: Transcribe with Whisper
    try:
        model = get_whisper_model()
        result = model.transcribe(audio_file_path, language="en")
        transcript = result["text"].strip()
    except Exception as e:
        print(f"❌ Transcription error: {e}")
        transcript = ""

    return transcript, duration


def get_audio_duration(audio_file_path: str) -> float:
    """Get the duration of an audio file in seconds."""
    try:
        y, sr = librosa.load(audio_file_path, sr=None, mono=True)
        return float(librosa.get_duration(y=y, sr=sr))
    except Exception:
        return 0.0
