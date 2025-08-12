import pytest
from fastapi.testclient import TestClient
import os
import asyncio
import pytest_asyncio
from app.main import app

# Base URL of the running FastAPI application
BASE_URL = "http://localhost:8000"

# Paths for dummy files
DUMMY_FILES_DIR = "tests/dummy_files"
SMALL_IMAGE_PATH = os.path.join(DUMMY_FILES_DIR, "small_image.jpg")
SMALL_VIDEO_PATH = os.path.join(DUMMY_FILES_DIR, "small_video.mp4")
LARGE_IMAGE_PATH = os.path.join(DUMMY_FILES_DIR, "large_image.jpg")
LARGE_VIDEO_PATH = os.path.join(DUMMY_FILES_DIR, "large_video.mp4")
INVALID_TYPE_FILE_PATH = os.path.join(DUMMY_FILES_DIR, "invalid_type.txt")

# --- Helper functions to create dummy files ---
def create_dummy_file(path, size_mb=0.001):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        # Write some dummy content
        f.write(b'\x00' * int(size_mb * 1024 * 1024))
    print(f"Created dummy file: {path} ({size_mb}MB)")

# --- Pytest fixtures ---
@pytest.fixture(scope="session", autouse=True) # Use session scope for file creation
def setup_dummy_files_session():
    # Create dummy files before tests run
    create_dummy_file(SMALL_IMAGE_PATH, size_mb=0.001)
    create_dummy_file(SMALL_VIDEO_PATH, size_mb=0.001)
    create_dummy_file(LARGE_IMAGE_PATH, size_mb=10) # Larger than 5MB limit
    create_dummy_file(LARGE_VIDEO_PATH, size_mb=60) # Larger than 50MB limit
    create_dummy_file(INVALID_TYPE_FILE_PATH, size_mb=0.001)

    yield {
        "small_image": SMALL_IMAGE_PATH,
        "small_video": SMALL_VIDEO_PATH,
        "large_image": LARGE_IMAGE_PATH,
        "large_video": LARGE_VIDEO_PATH,
        "invalid_type": INVALID_TYPE_FILE_PATH,
    }

    # Clean up dummy files after tests run
    if os.path.exists(DUMMY_FILES_DIR):
        for f in os.listdir(DUMMY_FILES_DIR):
            os.remove(os.path.join(DUMMY_FILES_DIR, f))
        os.rmdir(DUMMY_FILES_DIR)
    print("Cleaned up dummy files.")

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c
