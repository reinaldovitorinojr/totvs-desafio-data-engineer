import httpx
from app.config import INTERNAL_API_URL

client = httpx.AsyncClient(timeout=15)

async def get_internal_pokemon(identifier: str):

    response = await client.get(
        f"{INTERNAL_API_URL}/pokemon/{identifier}"
    )

    response.raise_for_status()

    return response.json()