from openai import OpenAI

from config import Settings


class LLMClient:
    def __init__(self, settings: Settings):
        self.settings = settings

        self.client = OpenAI(
            base_url=settings.openrouter_base_url,
            api_key=settings.openrouter_api_key
        )

    def generate(self, messages: list[dict[str, str]]) -> str:
        response = self.client.chat.completions.create(
            model=self.settings.openrouter_model,
            messages=messages,
            extra_body={"reasoning": {"enabled": True}},
            temperature=0.2
        )

        context = response.choices[0].message.content

        if not context:
            raise ValueError("Пустой ответ от модели")
        
        return context