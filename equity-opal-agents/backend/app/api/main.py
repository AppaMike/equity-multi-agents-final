from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from ..orchestration.orchestrator import Orchestrator

app = FastAPI(title="Equity Solar Agents API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orch = Orchestrator()

class ChatInput(BaseModel):
    session_id: str = "default"
    message: str     # ✅ Debe llamarse "message"

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/chat")
async def chat(input_data: ChatInput):
    output = orch.run(input_data.message, input_data.session_id)
    return output
