from fastapi import FastAPI, UploadFile, BackgroundTasks, Depends
from typing import Annotated
import uuid

from app.models import UploadResponse, UploadMetadata
from app.services.s3_service import upload_file_to_s3_local
from app.services.rabbitmq_service import publish_message
from app.tasks import process_kyc_document_task, process_kyc_video_task
from app.dependencies import get_db_session, validate_image_file, validate_video_file



app = FastAPI(
    title="Fast E-KYC System",
    description="High-performance E-KYC system with FastAPI, RabbitMQ, and local S3 simulation.",
    version="1.0.0",
)

@app.get("/", include_in_schema=False)
async def read_root():
    return {"message": "Welcome to the Fast E-KYC System API! Visit /docs for interactive API documentation."}

@app.get("/healthcheck")
async def healthcheck_endpoint():
    return {"status": "Healthcheck ok!"}

@app.post("/upload-document", response_model=UploadResponse)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: Annotated[UploadFile, Depends(validate_image_file)],
    metadata: Annotated[UploadMetadata, Depends(UploadMetadata.as_form)],
    db_session: Annotated[str, Depends(get_db_session)] # Example dependency
):
    # Simulate S3 upload (save to local disk)
    file_location = await upload_file_to_s3_local(file, "documents")

    # Generate a unique task ID
    task_id = str(uuid.uuid4())

    # Publish message to RabbitMQ for background processing
    message = {
        "task_id": task_id,
        "user_id": metadata.user_id,
        "file_path": file_location,
        "file_type": "document",
        "action": "process_kyc_document"
    }
    background_tasks.add_task(publish_message, "kyc_verification_queue", message)

    return UploadResponse(
        message="Document upload initiated successfully. Processing in background.",
        file_path=file_location,
        user_id=metadata.user_id,
        task_id=task_id
    )

@app.post("/upload-video", response_model=UploadResponse)
async def upload_video(
    background_tasks: BackgroundTasks,
    file: Annotated[UploadFile, Depends(validate_video_file)],
    metadata: Annotated[UploadMetadata, Depends(UploadMetadata.as_form)],
    db_session: Annotated[str, Depends(get_db_session)] # Example dependency
):
    # Simulate S3 upload (save to local disk)
    file_location = await upload_file_to_s3_local(file, "videos")

    # Generate a unique task ID
    task_id = str(uuid.uuid4())

    # Publish message to RabbitMQ for background processing
    message = {
        "task_id": task_id,
        "user_id": metadata.user_id,
        "file_path": file_location,
        "file_type": "video",
        "action": "process_kyc_video"
    }
    background_tasks.add_task(publish_message, "kyc_verification_queue", message)

    return UploadResponse(
        message="Video upload initiated successfully. Processing in background.",
        file_path=file_location,
        user_id=metadata.user_id,
        task_id=task_id
    )
