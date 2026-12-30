import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID_VALUE = os.getenv("ADMIN_ID")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN не задан. Добавь его в .env")

if not ADMIN_ID_VALUE:
    raise RuntimeError("ADMIN_ID не задан. Добавь его в .env")

try:
    ADMIN_ID = int(ADMIN_ID_VALUE)
except ValueError as exc:
    raise RuntimeError("ADMIN_ID должен быть числовым Telegram ID") from exc
