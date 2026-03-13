from domain.message import Message
from core.config import load_config
from domain.client_context import ClientContext
from repositories.client_config_repository import ClientConfigRepository
from llm.llm_factory import LLMFactory
from repositories.history_repository import HistoryRepository
from services.prompts import build_system_prompt

class ChatOrchestrator:
    def __init__(
        self,
        client_config_repo: ClientConfigRepository,
        llm_factory: LLMFactory,
        history_repo: HistoryRepository
    ):
        self.client_config_repo = client_config_repo
        self.llm_factory = llm_factory
        self.history_repo = history_repo

    def reply(self, client_context: ClientContext, text: str) -> str:
        clear_text = text.strip()

        if not clear_text:
            raise ValueError("Пустой запрос")

        client_config = self.client_config_repo.get_config_by_id(client_context.client_id)

        if not self.history_repo.has_messages(client_context):
            base_system_prompt = load_config().system_prompt
            system_message = build_system_prompt(base_system_prompt, client_config)
            self.history_repo.add_message(client_context, system_message)

        user_message = Message(role="user", content=clear_text)
        self.history_repo.add_message(client_context, user_message)

        llm_client = self.llm_factory.create(client_config)
        messages = self.history_repo.get_messages(client_context)
        answer = llm_client.generate(messages)
        assistant_message = Message(role="assistant", content=answer)
        self.history_repo.add_message(client_context, assistant_message)

        return answer
