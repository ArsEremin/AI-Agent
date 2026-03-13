from core.config import AppConfig
from domain.client_config import ClientConfig
from llm.llm_client import LLMClient

class LLMFactory:
    def __init__(self, app_config: AppConfig):
        self.app_config = app_config

    def create(self, client_config: ClientConfig):
        return LLMClient(
            self.app_config.openrouter_api_key,
            self.app_config.openrouter_base_url,
            client_config.model,
            client_config.temperature
        )
    