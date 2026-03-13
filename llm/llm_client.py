from openai import OpenAI

from domain.message import Message


class LLMClient:
    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        temperature: float
    ):
        self.model = model
        self.temperature = temperature

        self.client = OpenAI(
            base_url=base_url,
            api_key=api_key
        )

    def generate(self, messages: list[Message]) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=list(map(lambda message: message.to_openai(), messages)),
            extra_body={"reasoning": {"enabled": True}},
            temperature=self.temperature
        )

        context = response.choices[0].message.content

        if not context:
            raise ValueError("Пустой ответ от модели")
        
        return context