from telegram import Update

from domain.transport import TransportRequest
from services.transport_gateway import TransportGateway


class TelegramAdapter:
    def __init__(self, gateway: TransportGateway, client_id="telegram_default"):
        self.gateway = gateway
        self.client_id = client_id

    def build_request(self, update: Update):
        user = update.effective_user
        chat = update.effective_chat
        text = update.message.text

        return TransportRequest(
            client_id=self.client_id,
            user_id=f"tg_{user}",
            session_id= f"tg_{chat}",
            channel="telegram",
            text=text,
        )

    def message_handler(self, update: Update):
        request = self.build_request(update)
        response = self.gateway.handler(request)
        return response.answer