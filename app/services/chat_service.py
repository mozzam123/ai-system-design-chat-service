from app.llm.client import LLMClient
from app.llm.models import LLMRequest, LLMResponse


class ChatService:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    async def chat(self, request: LLMRequest) -> LLMResponse:
        return await self.llm_client.generate(request)