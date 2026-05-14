import time
import logging
import httpx
from agents import function_tool
from app.config import INTERNAL_API_URL
from app.state import LAST_SOURCE
import app.state as state

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@function_tool
async def buscar_pokemon(nome_ou_id: str):
    """
    Busca informações de um Pokémon.
    Prioriza API interna e usa PokéAPI
    como fallback.
    """
    start = time.time()
    logger.info(
        f"[TOOL] buscando pokemon={nome_ou_id}"
    )

    #
    # 1. API INTERNA
    #
    try:

        logger.info(
            "[SOURCE] tentando internal_api"
        )

        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{INTERNAL_API_URL}/pokemon/{nome_ou_id}",
                timeout=10
            )
            if response.status_code == 200:
                data = response.json()
                elapsed = round(
                    time.time() - start,
                    2
                )
                logger.info(
                    f"[SUCCESS] internal_api latency={elapsed}s"
                )
                state.LAST_SOURCE = "internal_api"
                return {
                    "source": "internal_api",
                    "message": f"""
Pokemon encontrado na API interna.

Nome: {data.get("name")}
ID: {data.get("id")}
Base Experience: {data.get("base_experience")}
"""
                }

    except Exception as e:
        logger.error(
            f"[ERROR] internal_api {str(e)}"
        )

    #
    # 2. POKEAPI FALLBACK
    #
    try:
        logger.info(
            "[SOURCE] tentando pokeapi"
        )
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"https://pokeapi.co/api/v2/pokemon/{nome_ou_id.lower()}",
                timeout=10
            )
            if response.status_code == 200:
                data = response.json()
                elapsed = round(
                    time.time() - start,
                    2
                )
                logger.info(
                    f"[SUCCESS] pokeapi latency={elapsed}s"
                )
                state.LAST_SOURCE = "pokeapi"
                return {
                    "source": "pokeapi",
                    "message": f"""
Pokemon encontrado na PokéAPI.

Nome: {data.get("name")}
ID: {data.get("id")}
Base Experience: {data.get("base_experience")}
"""
                }
    except Exception as e:
        logger.error(
            f"[ERROR] pokeapi {str(e)}"
        )

    #
    # 3. NÃO ENCONTRADO
    #
    state.LAST_SOURCE = "unknown"
    return {
        "source": "unknown",
        "message": f"""
Pokemon '{nome_ou_id}' não encontrado.
"""
    }