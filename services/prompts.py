from domain.message import Message
from domain.client_config import ClientConfig

def build_system_prompt(base_prompt, client_config: ClientConfig) -> Message:
    content = (
        f"{base_prompt}\n\n{client_config.system_prompt}\n\n"
        f"Отвечай ясно, структурированно и по делу."
        f"Если данных недостаточно, то прямо скажи об этом."
    )
    return Message(role="system", content=content)
