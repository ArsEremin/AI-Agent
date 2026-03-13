import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class AppConfig:
    openrouter_api_key: str
    openrouter_base_url: str
    system_prompt: str


def load_config() -> AppConfig:
    openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
    openrouter_base_url = os.getenv("OPENROUTER_BASE_URL")
    system_prompt = os.getenv("SYSTEM_PROMPT")

    return AppConfig(
        openrouter_api_key,
        openrouter_base_url,
        system_prompt
    )