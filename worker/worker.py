import os
import json
import asyncio
import aio_pika
from dotenv import load_dotenv

load_dotenv() # Load environment variables from .env file

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
RABBITMQ_USER = os.getenv("RABBITMQ_USER", "user")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS", "password")
QUEUE_NAME = "kyc_verification_queue"

async def process_message(message: aio_pika.IncomingMessage):
    async with message.process():
        try:
            payload = json.loads(message.body.decode())
            task_id = payload.get("task_id")
            user_id = payload.get("user_id")
            file_path = payload.get("file_path")
            file_type = payload.get("file_type")
            action = payload.get("action")

            print(f" [x] Received message: {payload}")

            if action == "process_kyc_document":
                print(f"Processing KYC document for user {user_id} from {file_path} (Task ID: {task_id})")
                # Simulate actual KYC document processing
                await asyncio.sleep(3)
                print(f"KYC document processing complete for user {user_id} (Task ID: {task_id})")
            elif action == "process_kyc_video":
                print(f"Processing KYC video for user {user_id} from {file_path} (Task ID: {task_id})")
                # Simulate actual KYC video processing (e.g., facial recognition, liveness detection)
                await asyncio.sleep(7)
                print(f"KYC video processing complete for user {user_id} (Task ID: {task_id})")
            else:
                print(f"Unknown action: {action} for task ID: {task_id}")

        except json.JSONDecodeError:
            print(f" [!] Failed to decode JSON message: {message.body.decode()}")
        except Exception as e:
            print(f" [!] Error processing message: {e}")

async def main():
    connection = None
    try:
        connection = await aio_pika.connect_robust(
            f"amqp://{RABBITMQ_USER}:{RABBITMQ_PASS}@{RABBITMQ_HOST}/"
        )

        async with connection:
            channel = await connection.channel()
            await channel.set_qos(prefetch_count=1) # Process one message at a time

            queue = await channel.declare_queue(QUEUE_NAME, durable=True)

            print(f" [*] Waiting for messages in {QUEUE_NAME}. To exit press CTRL+C")
            await queue.consume(process_message)

            # Keep the worker running
            await asyncio.Future()

    except aio_pika.exceptions.AMQPConnectionError as e:
        print(f" [!] Could not connect to RabbitMQ: {e}. Retrying in 5 seconds...")
        await asyncio.sleep(5)
        await main() # Retry connection
    except Exception as e:
        print(f" [!] An unexpected error occurred: {e}")
    finally:
        if connection and not connection.is_closed:
            await connection.close()

if __name__ == "__main__":
    asyncio.run(main())
