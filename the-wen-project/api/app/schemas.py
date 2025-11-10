from pydantic import BaseModel
from typing import Optional, Dict

class ChatRequest(BaseModel):
    user_id: str = "default"
    message: str

class ChatResponse(BaseModel):
    reply: str
    tokens: Optional[int] = None
    meta: Optional[Dict] = None
