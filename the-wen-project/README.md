# The Wen Project — AI Companion + Flywheel Buybacks 🤖🔁

An open-source **AI companion** for the WEN meta, with a **flywheel buyback engine** that turns revenue events into scheduled buybacks (safe **dry‑run** by default).

> Mission: *Turn “wen?” into a useful conversation — and a sustainable loop.*

---

## Features
- **Chat API** (FastAPI) with lightweight **memory (SQLite)**.
- **CLI** terminal client.
- **Discord bot stub** (for alerts & forwarding).
- **Flywheel Buybacks**: record revenue → periodic buyback decisions → simulated orders recorded to DB.
- **Safety-first**: `DRY_RUN=true` by default; no live trading adapters included.

---

## Quickstart

### 1) API
```bash
cp .env.example .env   # fill as needed
cd api
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8080
```

### 2) CLI
```bash
cd ../cli
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python wen.py
```

### 3) Record a revenue event
```bash
curl -X POST http://localhost:8080/treasury/event   -H "content-type: application/json"   -d '{"amount": 1000, "asset":"USDC", "tx_ref":"donation-001"}'
```

### 4) Start the flywheel worker
```bash
cd ../worker
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_worker.py
```

---

## Env Vars (.env)
```
# Model
MODEL_PROVIDER=openai
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
API_BASE_URL=http://localhost:8080

# Storage
WEN_DB_PATH=./wen.db

# Flywheel
DRY_RUN=true
BUYBACK_ASSET=SOL
BUYBACK_QUOTE=USDC
BUYBACK_PCT_OF_TREASURY=0.15
MIN_BUY_SIZE=50
MAX_BUY_SIZE=5000
```

---

## Architecture
```
the-wen-project/
├─ api/
│  ├─ app/
│  │  ├─ main.py      # REST endpoints
│  │  ├─ llm.py       # LLM adapter (dummy/OpenAI-compatible)
│  │  ├─ memory.py    # SQLite + memory/treasury tables
│  │  └─ schemas.py
│  └─ requirements.txt
├─ cli/
│  ├─ wen.py          # interactive terminal chat
│  └─ requirements.txt
├─ worker/
│  ├─ run_worker.py   # flywheel loop (dry-run by default)
│  └─ requirements.txt
├─ bots/discord/      # minimal stub
│  ├─ index.js
│  └─ package.json
├─ Dockerfile
├─ docker-compose.yml
├─ .env.example
├─ .gitignore
├─ LICENSE
├─ CONTRIBUTING.md
├─ CODE_OF_CONDUCT.md
└─ ROADMAP.md
```

---

## Flywheel Logic (overview)
1. **Ingest** revenue via `POST /treasury/event` (amount in quote asset, e.g., USDC).
2. **Decide** target buy size = clamp(`pct * last_24h_revenue`, `MIN_BUY_SIZE`, `MAX_BUY_SIZE`).
3. **Execute** with **mock adapter** (logs to `orders` table). Live adapters intentionally omitted.
4. **Announce** (optional): send alert from Discord stub.

> Edit `worker/run_worker.py` to change cadence or strategy.

---

## License
MIT
