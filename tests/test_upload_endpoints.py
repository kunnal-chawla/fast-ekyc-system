import pytest
import os

# Assuming DUMMY_FILES_DIR is defined in conftest.py and accessible
# For direct import, you might need to adjust sys.path or import from conftest
# For now, we'll assume the paths are known or passed via fixture

# Paths for dummy files (re-defined for clarity in this test file)
DUMMY_FILES_DIR = "tests/dummy_files"
SMALL_IMAGE_PATH = os.path.join(DUMMY_FILES_DIR, "small_image.jpg")
SMALL_VIDEO_PATH = os.path.join(DUMMY_FILES_DIR, "small_video.mp4")
LARGE_IMAGE_PATH = os.path.join(DUMMY_FILES_DIR, "large_image.jpg")
LARGE_VIDEO_PATH = os.path.join(DUMMY_FILES_DIR, "large_video.mp4")
INVALID_TYPE_FILE_PATH = os.path.join(DUMMY_FILES_DIR, "invalid_type.txt")

@pytest.mark.parametrize("user_id, document_type", [
    ("user123", "passport"),
    ("user456", "id_card"),
])
def test_upload_document_success(client, setup_dummy_files_session, user_id, document_type):
    with open(SMALL_IMAGE_PATH, "rb") as f:
        files = {"file": ("small_image.jpg", f, "image/jpeg")}
        data = {"user_id": user_id, "document_type": document_type}
        response = client.post("/upload-document", files=files, data=data)

    assert response.status_code == 200
    assert "message" in response.json()
    assert "file_path" in response.json()
    assert "user_id" in response.json()
    assert "task_id" in response.json()
    assert response.json()["user_id"] == user_id
    assert "Processing in background" in response.json()["message"]

def test_upload_document_invalid_type(client, setup_dummy_files_session):
    with open(INVALID_TYPE_FILE_PATH, "rb") as f:
        files = {"file": ("invalid_type.txt", f, "text/plain")}
        data = {"user_id": "user789", "document_type": "other"}
        response = client.post("/upload-document", files=files, data=data)

    assert response.status_code == 400
    assert "detail" in response.json()
    assert "Invalid image file type" in response.json()["detail"]

def test_upload_document_large_file(client, setup_dummy_files_session):
    with open(LARGE_IMAGE_PATH, "rb") as f:
        files = {"file": ("large_image.jpg", f, "image/jpeg")}
        data = {"user_id": "user999", "document_type": "license"}
        response = client.post("/upload-document", files=files, data=data)

    assert response.status_code == 400
    assert "detail" in response.json()
    assert "Image file size exceeds 5MB limit" in response.json()["detail"]

@pytest.mark.parametrize("user_id, video_type", [
    ("user101", "selfie_video"),
    ("user202", "liveness_check"),
])
def test_upload_video_success(client, setup_dummy_files_session, user_id, video_type):
    with open(SMALL_VIDEO_PATH, "rb") as f:
        files = {"file": ("small_video.mp4", f, "video/mp4")}
        data = {"user_id": user_id, "video_type": video_type}
        response = client.post("/upload-video", files=files, data=data)

    assert response.status_code == 200
    assert "message" in response.json()
    assert "file_path" in response.json()
    assert "user_id" in response.json()
    assert "task_id" in response.json()
    assert response.json()["user_id"] == user_id
    assert "Processing in background" in response.json()["message"]

def test_upload_video_invalid_type(client, setup_dummy_files_session):
    with open(INVALID_TYPE_FILE_PATH, "rb") as f:
        files = {"file": ("invalid_type.txt", f, "text/plain")}
        data = {"user_id": "user303", "video_type": "other"}
        response = client.post("/upload-video", files=files, data=data)

    assert response.status_code == 400
    assert "detail" in response.json()
    assert "Invalid video file type" in response.json()["detail"]

def test_upload_video_large_file(client, setup_dummy_files_session):
    with open(LARGE_VIDEO_PATH, "rb") as f:
        files = {"file": ("large_video.mp4", f, "video/mp4")}
        data = {"user_id": "user404", "video_type": "long_video"}
        response = client.post("/upload-video", files=files, data=data)

    assert response.status_code == 400
    assert "detail" in response.json()
    assert "Video file size exceeds 50MB limit." in response.json()["detail"]
