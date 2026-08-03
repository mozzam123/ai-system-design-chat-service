from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.conversation.store import ConversationStore
from app.core.config import settings
from app.llm.providers.groq import GroqClient
from app.services.chat_service import ChatService

app = FastAPI(title="AI System Design Chat Service")

llm_client = GroqClient(
    api_key=settings.llm_api_key,
    base_url=settings.llm_base_url,
    model=settings.llm_model,
)

conversation_store = ConversationStore()

chat_service = ChatService(
    llm_client=llm_client,
    conversation_store=conversation_store,
)

app.state.chat_service = chat_service

app.include_router(chat_router)