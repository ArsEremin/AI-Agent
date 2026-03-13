from dataclasses import dataclass


@dataclass
class ClientConfig:
    client_id: str
    model: str
    system_prompt: str
    temperature: float
