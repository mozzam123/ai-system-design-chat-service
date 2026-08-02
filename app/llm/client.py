from abc import ABC, abstractmethod
from app.llm.models import LLMRequest, LLMResponse


class LLMClient(ABC):
    @abstractmethod
    async def generate(self, request: LLMRequest) -> LLMResponse:
        """
        Generate a response from the LLM.
        """
        pass