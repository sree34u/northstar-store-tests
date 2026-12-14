import os

from dotenv import load_dotenv


load_dotenv()


API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://127.0.0.1:8000",
).rstrip("/")


API_TIMEOUT = int(
    os.getenv("API_TIMEOUT", "10000")
)


API_HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/json",
}