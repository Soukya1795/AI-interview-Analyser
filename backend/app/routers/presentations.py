import os
import uuid
from typing import List

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models.user import User
from ..models.presentation import Presentation
from ..schemas.presentation import PresentationResponse
from ..utils.auth import get_current_user
from .. import config

router = APIRouter(prefix="/presentations", tags=["Presentations"])

# Allowed audio and video file types (Whisper can extract audio from video files via ffmpeg)
ALLOWED_EXTENSIONS = {
    # Audio formats
    ".mp3", ".wav", ".m4a", ".ogg", ".flac", ".webm", ".aac", ".wma",
    # Video formats (Whisper extracts audio automatically)
    ".mp4", ".mov", ".avi", ".mkv", ".wmv", ".mpeg", ".mpg",
}
MAX_FILE_SIZE_BYTES = config.MAX_FILE_SIZE_MB * 1024 * 1024


@router.post("/upload", response_model=PresentationResponse)
async def upload_presentation(
    title: str = Form(...),
    audio_file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Upload an audio file for a new presentation.
    Validates file type and size before saving.
    """
    # Validate file extension
    file_ext = os.path.splitext(audio_file.filename)[1].lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type '{file_ext}' is not allowed. "
                   f"Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
        )

    # Read file content and validate size
    content = await audio_file.read()
    if len(content) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File is too large. Maximum allowed size is {config.MAX_FILE_SIZE_MB}MB."
        )

    # Create a unique folder per user to store their audio files
    user_upload_dir = os.path.join(config.UPLOAD_DIR, str(current_user.id))
    os.makedirs(user_upload_dir, exist_ok=True)

    # Generate a unique filename to prevent conflicts
    unique_filename = f"{uuid.uuid4()}{file_ext}"
    file_path = os.path.join(user_upload_dir, unique_filename)

    # Save file to disk
    with open(file_path, "wb") as f:
        f.write(content)

    # Create database record for this presentation
    presentation = Presentation(
        user_id=current_user.id,
        title=title,
        audio_file=file_path
    )
    db.add(presentation)
    db.commit()
    db.refresh(presentation)
    return presentation


@router.get("/", response_model=List[PresentationResponse])
def get_all_presentations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all presentations for the currently logged-in user."""
    presentations = (
        db.query(Presentation)
        .filter(Presentation.user_id == current_user.id)
        .order_by(Presentation.created_at.desc())
        .all()
    )
    return presentations


@router.get("/{presentation_id}", response_model=PresentationResponse)
def get_presentation(
    presentation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a single presentation by ID. Only returns if it belongs to the current user."""
    presentation = db.query(Presentation).filter(
        Presentation.id == presentation_id,
        Presentation.user_id == current_user.id
    ).first()

    if not presentation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Presentation not found."
        )
    return presentation


@router.delete("/{presentation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_presentation(
    presentation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Delete a presentation and its associated audio file.
    Only the owner can delete their own presentations.
    """
    presentation = db.query(Presentation).filter(
        Presentation.id == presentation_id,
        Presentation.user_id == current_user.id
    ).first()

    if not presentation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Presentation not found."
        )

    # Delete the audio file from disk if it exists
    if presentation.audio_file and os.path.exists(presentation.audio_file):
        os.remove(presentation.audio_file)

    # Delete from database (cascade will also delete the analysis)
    db.delete(presentation)
    db.commit()
