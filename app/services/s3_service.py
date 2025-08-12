import os
import aiofiles
from fastapi import UploadFile

UPLOAD_DIR = "uploads" # This will be mounted from the host

async def upload_file_to_s3_local(file: UploadFile, file_type: str) -> str:
    """
    Simulates uploading a file to S3 by saving it to a local directory.
    """
    # Ensure the upload directory exists
    type_dir = os.path.join(UPLOAD_DIR, file_type)
    os.makedirs(type_dir, exist_ok=True)

    file_location = os.path.join(type_dir, file.filename)
    async with aiofiles.open(file_location, "wb") as out_file:
        while content := await file.read(1024):  # read in chunks
            await out_file.write(content)
    return file_location
