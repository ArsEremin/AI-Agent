from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    client_id: str = Field(..., min_length=1, description="Идентификатор клиента")
    user_id: str = Field(..., min_length=1, description="Идентификатор пользователя")
    session_id: str = Field(..., min_length=1, description="Идентификатор сессии")
    channel: str = Field(..., min_length=1, description="Канал трафика")
    text: str = Field(..., min_length=1, description="Текст пользовательского запроса")


class ResetRequest(BaseModel):
    client_id: str = Field(..., min_length=1, description="Идентификатор клиента")
    user_id: str = Field(..., min_length=1, description="Идентификатор пользователя")
    session_id: str = Field(..., min_length=1, description="Идентификатор сессии")


class ChatResponse(BaseModel):
    answer: str