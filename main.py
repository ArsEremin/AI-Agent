from domain.client_context import ClientContext
from core.config import load_config, AppConfig
from llm.llm_factory import LLMFactory
from repositories.history_repository import HistoryRepository
from repositories.client_config_repository import ClientConfigRepository
from services.chat_orchestrator import ChatOrchestrator

def main() -> None:
    """Точка входа"""
    print("Запуск проекта AI Агент")
    app_config: AppConfig = load_config()

    client_config_repo = ClientConfigRepository()
    llm_factory = LLMFactory(app_config)
    history_repo = HistoryRepository()

    orchestrator = ChatOrchestrator(
        client_config_repo,
        llm_factory,
        history_repo
    )

    client_id = input("Введите client_id: ")
    client_context = ClientContext(client_id, "Test User", "001")
    while True:
        text = input("Введите запрос: ")
        answer = orchestrator.reply(client_context, text)
        print(f"Ответ модели: {answer}")

if __name__ == "__main__":
    main()