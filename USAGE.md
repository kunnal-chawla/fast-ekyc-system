# How to Use the Fast E-KYC System

This guide explains how to interact with and observe the Fast E-KYC system running locally via Docker Compose.

## Project Overview

The system is composed of three main services:

1.  **`fastapi_app`**: This is the core API gateway. It handles user requests for document and video uploads. Upon receiving a file, it saves it locally (simulating AWS S3 storage) and then publishes a message to RabbitMQ for asynchronous background processing.

2.  **`rabbitmq`**: This acts as the message broker. It ensures reliable queuing and delivery of tasks (messages) between the FastAPI application and the KYC worker.

3.  **`kyc_worker`**: This is a background microservice responsible for processing the KYC tasks. It continuously listens for messages from RabbitMQ, and when a message is received, it performs simulated KYC verification or video processing.

## How to Interact with the System

### 1. Access the FastAPI Application

The FastAPI application provides a web interface and API endpoints.

*   **Base URL**: `http://localhost:8000`
*   **Interactive API Documentation (Swagger UI)**: `http://localhost:8000/docs`
    *   This is the recommended way to test the API endpoints directly from your web browser.

### 2. Upload Documents or Videos

You can upload files using the interactive Swagger UI or by using `curl` commands from your terminal.

**Using `curl` (replace `/path/to/your/file` with an actual file path on your local machine):**

*   **Upload a Document:**
    ```bash
    curl -X POST "http://localhost:8000/upload-document" \
         -H "accept: application/json" \
         -H "Content-Type: multipart/form-data" \
         -F "file=@/path/to/your/document.pdf" \
         -F "user_id=user123"
    ```

*   **Upload a Video:**
    ```bash
    curl -X POST "http://localhost:8000/upload-video" \
         -H "accept: application/json" \
         -H "Content-Type: multipart/form-data" \
         -F "file=@/path/to/your/video.mp4" \
         -F "user_id=user123"
    ```

**Important Note:** The FastAPI application will respond almost instantly after receiving the file. The actual processing (like KYC verification or video analysis) happens in the background by the `kyc_worker` service.

### 3. Observe Background Processing

To see the asynchronous workflow in action, monitor the logs of your Docker containers:

*   **For FastAPI App logs (to see messages being published to RabbitMQ):**
    Open a new terminal and run:
    ```bash
    docker-compose logs -f fastapi_app
    ```

*   **For KYC Worker logs (to see messages being consumed and processed):**
    Open another new terminal and run:
    ```bash
    docker-compose logs -f kyc_worker
    ```
    You will observe log messages indicating when a file is received by the worker and when its simulated processing begins and completes.

### 4. Check Local Storage

All uploaded documents and videos are saved to the `uploads` directory within your project's root. They are organized into `uploads/documents` and `uploads/videos` subdirectories.

### 5. Monitor RabbitMQ (Optional)

You can access the RabbitMQ management interface to get a visual overview of the message queues and message flow.

*   **RabbitMQ Management UI**: `http://localhost:15672`
*   **Login Credentials**: 
    *   **Username**: `user`
    *   **Password**: `password`

Within the UI, navigate to the "Queues" tab to see the `kyc_verification_queue` and observe messages being added and consumed.
