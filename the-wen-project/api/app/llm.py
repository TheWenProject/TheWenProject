import os, httpx

PROVIDER = os.getenv("MODEL_PROVIDER", "dummy")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
SYSTEM = "You are Wen, a concise, friendly AI companion."

async def chat(prompt: str) -> str:
    if PROVIDER == "dummy" or not OPENAI_API_KEY:
        return f"[WEN] {prompt[:180]}"
    headers = {"Authorization": f"Bearer {OPENAI_API_KEY}"}
    payload = {
        "model": MODEL,
        "messages": [{"role":"system","content":SYSTEM},{"role":"user","content":prompt}],
    }
    async with httpx.AsyncClient(base_url=BASE_URL, timeout=60) as client:
        r = await client.post("/chat/completions", headers=headers, json=payload)
        r.raise_for_status()
        data = r.json()
        return data["choices"][0]["message"]["content"]
