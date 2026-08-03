from pydantic import BaseModel, Field
from app.llm.models import Message


class Conversation(BaseModel):
    id: str
    messages: list[Message] = Field(default_factory=list)