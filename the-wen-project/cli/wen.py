import os, requests
from dotenv import load_dotenv
from prompt_toolkit import PromptSession

load_dotenv()
API = os.getenv("API_BASE_URL", "http://localhost:8080")
USER = os.getenv("CLI_USER_ID", "cli-user")

def chat(msg: str):
    r = requests.post(f"{API}/chat", json={"user_id": USER, "message": msg})
    r.raise_for_status()
    return r.json()["reply"]

def main():
    print("Wen CLI — type 'exit' to quit")
    s = PromptSession()
    while True:
        q = s.prompt("> ")
        if q.strip().lower() in {"exit", "quit"}:
            break
        try:
            print(chat(q))
        except Exception as e:
            print("error:", e)

if __name__ == "__main__":
    main()
