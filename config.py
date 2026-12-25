import os
from dotenv import load_dotenv

load_dotenv()

TOKEN : str = os.getenv("BOT_TOKEN", "")
ADMINID: int | None = int(raw_admin) if (raw_admin := os.getenv("ADMIN_ID")) else None

MINSIZE_PLAYER: int = int(os.getenv("MINSIZE_PLAYER", "3"))
MAXSIZE_PLAYER: int = int(os.getenv("MAXSIZE_PLAYER", "20"))

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is not set. Copy .env.example to .env and fill it.")