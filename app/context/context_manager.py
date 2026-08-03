from app.llm.models import Message


class ContextManager:
    def __init__(self, max_messages: int = 20):
        self.max_messages = max_messages

    def build_context(
        self,
        messages: list[Message],
    ) -> list[Message]:
        return messages[-self.max_messages :]