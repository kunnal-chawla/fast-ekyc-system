from fastapi import UploadFile, HTTPException, Depends
import asyncio
from typing import Annotated

from app.config import ALLOWED_IMAGE_TYPES, ALLOWED_VIDEO_TYPES, MAX_IMAGE_SIZE_MB, MAX_VIDEO_SIZE_MB

# Placeholder for database connection or other resource dependencies
async def get_db_session():
    """Simulates getting a database session."""
    print("Getting DB session (placeholder)...")
    yield "db_session_object" # In a real app, this would yield a database session
    print("Closing DB session (placeholder)...")

async def validate_image_file(file: UploadFile) -> UploadFile:
    """Validates an uploaded image file for type and size."""
    if not file.filename:
        raise HTTPException(status_code=400, detail="No image file provided.")

    if file.content_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(status_code=400, detail=f"Invalid image file type. Allowed types: {', '.join(ALLOWED_IMAGE_TYPES)}.")

    # Read file content to check size and then reset pointer
    file_content = await file.read()
    if len(file_content) > MAX_IMAGE_SIZE_MB * 1024 * 1024:
        raise HTTPException(status_code=400, detail=f"Image file size exceeds {MAX_IMAGE_SIZE_MB}MB limit.")
    await file.seek(0) # Reset file pointer for subsequent reads (e.g., by s3_service)

    return file

async def validate_video_file(file: UploadFile) -> UploadFile:
    """Validates an uploaded video file for type and size."""
    if not file.filename:
        raise HTTPException(status_code=400, detail="No video file provided.")

    if file.content_type not in ALLOWED_VIDEO_TYPES:
        raise HTTPException(status_code=400, detail=f"Invalid video file type. Allowed types: {', '.join(ALLOWED_VIDEO_TYPES)}.")

    # Read file content to check size and then reset pointer
    file_content = await file.read()
    if len(file_content) > MAX_VIDEO_SIZE_MB * 1024 * 1024:
        raise HTTPException(status_code=400, detail=f"Video file size exceeds {MAX_VIDEO_SIZE_MB}MB limit.")
    await file.seek(0) # Reset file pointer for subsequent reads (e.g., by s3_service)

    return file