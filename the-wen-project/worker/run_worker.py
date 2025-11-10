import os, time, schedule, sqlite3
from dotenv import load_dotenv
from datetime import datetime, timedelta

load_dotenv()

DB = os.getenv("WEN_DB_PATH", "./wen.db")
DRY_RUN = os.getenv("DRY_RUN", "true").lower() == "true"
BUYBACK_ASSET = os.getenv("BUYBACK_ASSET", "SOL")
BUYBACK_QUOTE = os.getenv("BUYBACK_QUOTE", "USDC")
BUYBACK_PCT = float(os.getenv("BUYBACK_PCT_OF_TREASURY", "0.15"))
MIN_BUY = float(os.getenv("MIN_BUY_SIZE", "50"))
MAX_BUY = float(os.getenv("MAX_BUY_SIZE", "5000"))

def conn():
    return sqlite3.connect(DB)

def treasury_24h_quote_total():
    since = (datetime.utcnow() - timedelta(hours=24)).isoformat(" ")
    with conn() as con:
        cur = con.execute("SELECT COALESCE(SUM(amount),0) FROM treasury_events WHERE ts >= ? AND asset = ?", (since, BUYBACK_QUOTE))
        total, = cur.fetchone()
        return float(total or 0.0)

def record_order(size_quote: float, price: float = 0.0, status="FILLED", txid=""):
    with conn() as con:
        con.execute("INSERT INTO orders(side, base, quote, size_quote, price, status, txid) VALUES (?, ?, ?, ?, ?, ?, ?)",
                    ("BUY", BUYBACK_ASSET, BUYBACK_QUOTE, size_quote, price, "DRY_RUN" if DRY_RUN else status, txid))

def decide_and_buy():
    treasury = treasury_24h_quote_total()
    target = max(MIN_BUY, min(MAX_BUY, treasury * BUYBACK_PCT))
    if target < MIN_BUY:
        print(f"[flywheel] Skipping — target {target:.2f} < MIN_BUY {MIN_BUY}")
        return
    price = 1.0  # mock price placeholder
    if DRY_RUN:
        print(f"[flywheel] DRY_RUN BUY {BUYBACK_ASSET} with {target:.2f} {BUYBACK_QUOTE} @ {price}")
        record_order(target, price, status="DRY_RUN")
    else:
        print(f"[flywheel] LIVE trading not implemented — enable DRY_RUN")
        record_order(target, price, status="NOT_IMPLEMENTED")

def job():
    print(f"[flywheel] tick @ {datetime.utcnow().isoformat()}")
    decide_and_buy()

def main():
    print("[flywheel] started DRY_RUN=", DRY_RUN, "DB=", DB)
    schedule.every(5).minutes.do(job)
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
