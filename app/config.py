import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    openrouter_api_key: str
    openrouter_model: str
    openrouter_base_url: str
    qdrant_url: str
    system_prompt: str


def load_config() -> Settings:
    openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
    openrouter_model = os.getenv("OPENROUTER_MODEL")
    openrouter_base_url = os.getenv("OPENROUTER_BASE_URL")
    qdrant_url = os.getenv("QDRANT_URL")
    system_prompt = os.getenv("SYSTEM_PROMPT")

    return Settings(
        openrouter_api_key,
        openrouter_model,
        openrouter_base_url,
        qdrant_url,
        system_prompt
    )