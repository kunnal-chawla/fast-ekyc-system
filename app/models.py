from pydantic import BaseModel, Field
from fastapi import Form # Import Form for as_form method

class UploadResponse(BaseModel):
    message: str
    file_path: str
    user_id: str
    task_id: str = None # Optional: if we want to track background tasks

class UploadMetadata(BaseModel):
    user_id: str = Field(..., min_length=1, max_length=50, description="User ID associated with the upload")

    @classmethod
    def as_form(
        cls,
        user_id: str = Form(..., min_length=1, max_length=50, description="User ID associated with the upload"),
    ):
        return cls(user_id=user_id)
