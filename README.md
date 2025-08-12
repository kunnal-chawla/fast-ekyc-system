# Fast E-KYC System

This project demonstrates a high-performance E-KYC system using FastAPI, RabbitMQ, and Docker, with local simulation of AWS S3 for file storage.

## Services

- **FastAPI App**: Handles API requests, file uploads, and publishes messages to RabbitMQ.
- **RabbitMQ**: Message broker for asynchronous communication.
- **KYC Worker**: Consumes messages from RabbitMQ and performs background KYC verification tasks.

## Setup and Run

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd fast-ekyc-system
    ```

2.  **Build and run with Docker Compose:**
    ```bash
    docker-compose up --build
    ```
    This will:
    *   Build the Docker images for the FastAPI app and the KYC worker.
    *   Start RabbitMQ, the FastAPI app, and the KYC worker.
    *   Create an `uploads` directory in the project root to simulate S3 storage.

3.  **Access Services:**
    *   FastAPI App: `http://localhost:8000`
    *   RabbitMQ Management UI: `http://localhost:15672` (Login with `user`/`password`)

## Usage

### Upload Document

```bash
curl -X POST "http://localhost:8000/upload-document" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@/path/to/your/document.pdf" \
     -F "user_id=user123"
```
Replace `/path/to/your/document.pdf` with the actual path to a document file on your local machine.

### Upload Video

```bash
curl -X POST "http://localhost:8000/upload-video" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@/path/to/your/video.mp4" \
     -F "user_id=user123"
```
Replace `/path/to/your/video.mp4` with the actual path to a video file on your local machine.

## How it Works

1.  When a user uploads a document or video via the FastAPI app:
    *   The file is immediately saved to the local `uploads` directory (simulating S3 upload).
    *   A message containing the file path and user ID is published to a RabbitMQ queue.
    *   The FastAPI app returns an immediate response to the user.
2.  The KYC worker, listening to the RabbitMQ queue, receives the message.
3.  The worker then processes the file (e.g., performs KYC verification, video processing) in the background.

## Testing

This project uses `pytest` for running tests. Test files are located in the `tests/` directory.

### Running Tests

To run all tests, navigate to the project root directory and execute:

```bash
pytest
```

This will discover and run all tests in the `tests/` directory.

### Test Fixtures and Dummy Files

The `tests/conftest.py` file contains shared fixtures and setup for tests, including:

*   **`client` fixture**: Provides a `TestClient` instance for making HTTP requests to the FastAPI application directly, without needing to run the server.
*   **`setup_dummy_files_session` fixture**: Creates dummy image and video files (small, large, and invalid types) in `tests/dummy_files` for use in upload tests. These files are automatically cleaned up after the test session.

### Test Structure

*   `tests/test_api.py`: Contains tests for general API endpoints like `/` and `/healthcheck`.
*   `tests/test_upload_endpoints.py`: Contains tests for the file upload endpoints (`/upload-document` and `/upload-video`), covering successful uploads, invalid file types, and files exceeding size limits.
