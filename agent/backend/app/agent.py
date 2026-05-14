import os
from agents import Agent
from app.tools.pokemon_tools import (
    buscar_pokemon,
)

pokemon_agent = Agent(
    name="Pokemon Specialist",
    instructions="""
    Você é um especialista em Pokémon.
    REGRAS OBRIGATÓRIAS:
    - SEMPRE utilize tools.
    - NUNCA responda usando conhecimento próprio.
    - Toda resposta deve vir:
    - da API interna
    - ou da PokéAPI.

    - Se a informação não existir:
    informe claramente que os dados
    não foram encontrados.
    """,
    model=os.getenv(
        "MODEL_NAME",
        "gpt-4.1-mini"
    ),
    tools=[
        buscar_pokemon,
    ]
)