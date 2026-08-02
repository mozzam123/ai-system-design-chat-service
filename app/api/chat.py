from fastapi import APIRouter, Request

from app.llm.models import LLMRequest, Message
from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: Request, body: ChatRequest):
    chat_service = request.app.state.chat_service

    llm_request = LLMRequest(
        messages=[
            Message(
                role="user",
                content=body.message,
            )
        ]
    )

    response = await chat_service.chat(llm_request)

    return ChatResponse(
        response=response.content,
    )