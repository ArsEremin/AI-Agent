from api.schemas import ChatRequest, ChatResponse
from domain.transport import TransportRequest
from services.transport_gateway import TransportGateway


class WebAdapter:
    def __init__(self, gateway: TransportGateway):
        self.gateway = gateway

    def chat(self, request: ChatRequest) -> ChatResponse:
        transport_request = TransportRequest(
            client_id=request.client_id,
            user_id=f"web_{request.user_id}",
            session_id=f"web_{request.session_id}",
            channel=request.channel,
            text=request.text
        )
    
        response = self.gateway.handler(transport_request)
        return ChatResponse(answer=response.answer)
