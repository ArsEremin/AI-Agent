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

from core.config import load_config
from llm.llm_factory import LLMFactory
from repositories.client_config_repository import ClientConfigRepository
from repositories.history_repository import HistoryRepository
from services.chat_orchestrator import ChatOrchestrator
from services.transport_gateway import TransportGateway
from transports.telegram.telegram_adapter import TelegramAdapter

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
BACKEND_API_URL = os.getenv("BACKEND_API_URL")


def build_runtime() -> tuple[TransportGateway, HistoryRepository]:
    app_config = load_config()
    client_config_repo = ClientConfigRepository()
    llm_factory = LLMFactory(app_config)
    history_repo = HistoryRepository()

    orchestrator = ChatOrchestrator(
        client_config_repo,
        llm_factory,
        history_repo
    )

    gateway = TransportGateway(orchestrator)

    return gateway, history_repo


gateway, history_repo = build_runtime()
telegram_adapter = TelegramAdapter(
    gateway=gateway,
    client_id="telegram_default"
)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Бот подключен к AI Agent. Жду сообщений...")


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    answer = telegram_adapter.message_handler(update)
    await update.message.reply_text(answer)


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))

    app.run_polling()


if __name__ == "__main__":
    main()