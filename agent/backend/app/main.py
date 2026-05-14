from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from agents import Runner
from app.agent import pokemon_agent
import app.state as state

app = FastAPI()

#
# CORS
#
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#
# Request model
#
class ChatRequest(BaseModel):
    message: str

#
# Healthcheck
#
@app.get("/health")
async def health():
    return {
        "status": "ok"
    }

#
# Chat endpoint
#
@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        #
        # Reseta source antes da execução
        #
        state.LAST_SOURCE = "unknown"

        #
        # Executa agente
        #
        result = await Runner.run(
            pokemon_agent,
            input=request.message
        )
        #
        # Resposta final do agente
        #
        response_data = result.final_output
        print("DEBUG RESPONSE:", response_data)
        print("DEBUG TYPE:", type(response_data))
        print("DEBUG SOURCE:", state.LAST_SOURCE)
        #
        # Caso retorno seja string
        #
        if isinstance(response_data, str):
            return {
                "response": response_data,
                "source": state.LAST_SOURCE
            }
        #
        # Caso retorno seja dict
        #
        elif isinstance(response_data, dict):

            return {
                "response": response_data.get(
                    "message",
                    str(response_data)
                ),
                "source": response_data.get(
                    "source",
                    state.LAST_SOURCE
                )
            }

        #
        # Fallback genérico
        #
        return {
            "response": str(response_data),
            "source": state.LAST_SOURCE
        }

    except Exception as e:
        print("ERROR:", str(e))
        return {
            "response": f"Erro ao consultar agente: {str(e)}",
            "source": "error"
        }