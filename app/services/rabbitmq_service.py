import os
import json
import aio_pika
from dotenv import load_dotenv

load_dotenv() # Load environment variables from .env file

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
RABBITMQ_USER = os.getenv("RABBITMQ_USER", "user")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS", "password")

async def get_rabbitmq_connection():
    """Establishes and returns a RabbitMQ connection."""
    return await aio_pika.connect_robust(
        f"amqp://{RABBITMQ_USER}:{RABBITMQ_PASS}@{RABBITMQ_HOST}/"
    )

async def publish_message(queue_name: str, message: dict):
    """Publishes a message to the specified RabbitMQ queue."""
    connection = None
    try:
        connection = await get_rabbitmq_connection()
        async with connection:
            channel = await connection.channel()
            await channel.declare_queue(queue_name, durable=True)
            await channel.default_exchange.publish(
                aio_pika.Message(body=json.dumps(message).encode()),
                routing_key=queue_name,
            )
            print(f" [x] Sent '{message}' to queue '{queue_name}'")
    except Exception as e:
        print(f"Error publishing message to RabbitMQ: {e}")
    finally:
        if connection and not connection.is_closed:
            await connection.close()
