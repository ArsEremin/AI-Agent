import os
from urllib import response 

from dotenv import load_dotenv
import requests
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
BACKEND_API_URL = os.getenv("BACKEND_API_URL")

def build_chat_payload(update: Update, text: str) -> dict:
    user = update.effective_user
    chat = update.effective_chat

    return {
        "client_id": "telegram_default",
        "user_id": f"tg_{user}",
        "session_id": f"tg_{chat}",
        "channel": "telegram",
        "text": text
    }


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Бот подключен к AI Agent. Жду сообщений...")


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    payload = build_chat_payload(update, update.message.text)
    response = requests.post(f"{BACKEND_API_URL}/v1/chat", json=payload, timeout=60)
    data = response.json()
    answer = data.get("answer")

    await update.message.reply_text(answer)


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))

    app.run_polling()


if __name__ == "__main__":
    main()