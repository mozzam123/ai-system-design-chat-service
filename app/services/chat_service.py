from app.conversation.models import Conversation
from app.conversation.store import ConversationStore
from app.llm.client import LLMClient
from app.llm.models import LLMRequest, LLMResponse, Message
from app.context.context_manager import ContextManager


class ChatService:
    def __init__(
        self,
        llm_client: LLMClient,
        conversation_store: ConversationStore,
        context_manager: ContextManager,
    ):
        self.llm_client = llm_client
        self.conversation_store = conversation_store,
        self.context_manager = context_manager

    async def chat(
        self,
        conversation_id: str,
        user_message: str,
    ) -> LLMResponse:

        conversation = self.conversation_store.get(conversation_id)

        if conversation is None:
            conversation = Conversation(id=conversation_id)

        conversation.messages.append(
            Message(
                role="user",
                content=user_message,
            )
        )

        llm_request = LLMRequest(
            messages=self.context_manager.build_context(conversation.messages))

        response = await self.llm_client.generate(llm_request)

        conversation.messages.append(
            Message(
                role="assistant",
                content=response.content,
            )
        )

        self.conversation_store.save(conversation)

        return response