from dataclasses import dataclass


@dataclass(frozen=True)
class TransportRequest:
    client_id: str
    user_id: str
    session_id: str
    channel: str
    text: str


@dataclass(frozen=True)
class TransportResponse:
    answer: str
