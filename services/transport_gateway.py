from domain.client_context import ClientContext
from domain.transport import TransportRequest, TransportResponse
from services.chat_orchestrator import ChatOrchestrator

class TransportGateway:
    def __init__(self, orchestrator: ChatOrchestrator):
        self.orchestrator = orchestrator
    
    def handler(self, request: TransportRequest) -> TransportResponse:
        context = ClientContext(
            client_id=request.client_id,
            user_id=request.user_id,
            session_id=request.session_id
        )

        answer = self.orchestrator.reply(context, request.text)
        return TransportResponse(answer=answer)
