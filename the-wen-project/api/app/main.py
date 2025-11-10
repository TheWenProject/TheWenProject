import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from .schemas import ChatRequest, ChatResponse
from . import memory, llm

app = FastAPI(title="The Wen Project API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

memory.init(); memory.init_flywheel()

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    notes = memory.get_all(req.user_id)
    mem_str = "\n".join([f"{k}: {v}" for k,v in notes])
    final_prompt = f"Context for user {req.user_id}:\n{mem_str}\n---\nUser message: {req.message}"
    reply = await llm.chat(final_prompt)
    return ChatResponse(reply=reply)

class TreasuryEventIn(BaseModel):
    amount: float
    asset: str = "USDC"
    tx_ref: Optional[str] = ""

@app.post("/treasury/event")
def treasury_event(evt: TreasuryEventIn):
    memory.add_treasury_event(evt.amount, evt.asset, evt.tx_ref or "")
    return {"ok": True}

@app.get("/treasury/events")
def treasury_events(limit: int = 100):
    return {"items": memory.list_treasury_events(limit)}
