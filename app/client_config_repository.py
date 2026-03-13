from client_config import ClientConfig


class ClientConfigRepository:
    def __init__(self):
        self._configs: dict[str, ClientConfig] = {
            "Softline": ClientConfig(
                client_id="Softline",
                model="deepseek/deepseek-v3.2",
                system_prompt="Деловой стиль общения",
                temperature=0.2
            ),
            "Moscow State University": ClientConfig(
                client_id="Moscow State University",
                model_name="qwen/qwen3.5-9b",
                system_prompt="Научный стиль общения",
                temperature=0.5
            )
        }
    
    def get_config_by_id(self, client_id: str) -> ClientConfig:
        config = self._configs.get(client_id)

        if config is None:
            raise ValueError(f"Конфигурация для клиента {client_id} не найдена")
        
        return config

