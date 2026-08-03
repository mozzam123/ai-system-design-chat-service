from fastapi import APIRouter, Request

from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: Request, body: ChatRequest):

    chat_service = request.app.state.chat_service

    response = await chat_service.chat(
        conversation_id=body.conversation_id,
        user_message=body.message,
    )

    return ChatResponse(
        response=response.content,
    )