import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

OPENAI_BASE_URL = os.getenv(
    "OPENAI_BASE_URL",
    "https://api.openai.com/v1"
)

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "gpt-4.1-mini"
)

INTERNAL_API_URL = os.getenv(
    "INTERNAL_API_URL",
    "http://pokemon-api:8000"
)

POKEAPI_URL = os.getenv(
    "POKEAPI_URL",
    "https://pokeapi.co/api/v2"
)