from dataclasses import dataclass


@dataclass
class Message:
    role: str
    content: str

    def to_openai(self) -> dict:
        return {"role": self.role, "content": self.content}
