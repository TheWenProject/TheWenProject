import sqlite3, os

DB_PATH = os.getenv("WEN_DB_PATH", "./wen.db")

def _conn():
    return sqlite3.connect(DB_PATH)

def init():
    with _conn() as con:
        con.execute("CREATE TABLE IF NOT EXISTS memory (user_id TEXT, key TEXT, value TEXT)")
        con.execute("CREATE INDEX IF NOT EXISTS idx_mem_user ON memory(user_id)")

def init_flywheel():
    with _conn() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS treasury_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ts DATETIME DEFAULT CURRENT_TIMESTAMP,
            amount REAL,
            asset TEXT,
            tx_ref TEXT
        )""")
        con.execute("""CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ts DATETIME DEFAULT CURRENT_TIMESTAMP,
            side TEXT,
            base TEXT,
            quote TEXT,
            size_quote REAL,
            price REAL,
            status TEXT,
            txid TEXT
        )""")

def put(user_id: str, key: str, value: str):
    with _conn() as con:
        con.execute("DELETE FROM memory WHERE user_id=? AND key=?", (user_id, key))
        con.execute("INSERT INTO memory(user_id, key, value) VALUES (?, ?, ?)", (user_id, key, value))

def get_all(user_id: str):
    with _conn() as con:
        cur = con.execute("SELECT key, value FROM memory WHERE user_id=?", (user_id,))
        return cur.fetchall()

def add_treasury_event(amount: float, asset: str, tx_ref: str = ""):
    with _conn() as con:
        con.execute("INSERT INTO treasury_events(amount, asset, tx_ref) VALUES (?, ?, ?)", (amount, asset, tx_ref))

def list_treasury_events(limit: int = 100):
    with _conn() as con:
        cur = con.execute("SELECT id, ts, amount, asset, tx_ref FROM treasury_events ORDER BY id DESC LIMIT ?", (limit,))
        rows = cur.fetchall()
        return [{"id": r[0], "ts": r[1], "amount": r[2], "asset": r[3], "tx_ref": r[4]} for r in rows]
