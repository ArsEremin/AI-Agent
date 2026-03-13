from domain.client_context import ClientContext
from domain.message import Message


class HistoryRepository:
    def __init__(self, max_messages: int = 10):
        self.max_messages = max_messages
        self._storage: dict[ClientContext, list[Message]] = {}
    
    def add_message(self, context: ClientContext, message: Message):
        if context not in self._storage:
            self._storage[context] = []
        
        self._storage[context].append(message)
        self._trim_history(context)
    
    def _trim_history(self, context: ClientContext):
        messages = self._storage[context]

        if len(messages) <= self.max_messages:
            return
        
        system_messages = [msg for msg in messages if msg.role == "system"]
        not_system_messages = [msg for msg in messages if msg.role != "system"]

        diff = len(messages) - self.max_messages

        trimmed_messages = not_system_messages[diff:]

        self._storage[context] = system_messages + trimmed_messages

    def get_messages(self, context: ClientContext) -> list[Message]:
        return self._storage.get(context, []).copy()

    def remove_messages(self, context: ClientContext):
        self._storage[context] = []

    def has_messages(self, context: ClientContext) -> bool:
        return context in self._storage and len(self._storage[context]) > 0


if __name__ == "__main__":
    history = HistoryRepository()
    client = ClientContext("Softline", "Teacher", "001")
    message1 = Message(role="system", content="Используй юридические термины")
    message2 = Message(role="user", content="Кратко расскажи, как вернуть ноутбук по гарантии")

    history.add_message(client, message1)
    history.add_message(client, message2)

    for msg in history.get_messages(client):
        print(msg)