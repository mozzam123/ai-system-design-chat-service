from pydantic import BaseModel


class Message(BaseModel):
    role: str
    content: str


class LLMRequest(BaseModel):
    messages: list[Message]
    temperature: float = 0.7
    max_tokens: int = 1024


class TokenUsage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class LLMResponse(BaseModel):
    content: str
    usage: TokenUsage | None = None
    finish_reason: str | None = None