from sqlalchemy.orm import Session
from httpx import AsyncClient
from .chat_service import ChatService
from ..models import ChatMessage
from ..schemas import ChatRequest, ChatResponse


chat_service = ChatService()


async def handle_chat_request(
    request: ChatRequest,
    user_id: int,
    db: Session
) -> ChatResponse:
    response = await chat_service.generate_chat_response(request.message, request.model, request.stream)

    chat_message = ChatMessage(
        user_id=user_id,
        role="user",
        content=request.message,
        model_used=request.model
    )
    db.add(chat_message)

    assistant_message = ChatMessage(
        user_id=user_id,
        role="assistant",
        content=response,
        model_used=request.model
    )
    db.add(assistant_message)
    db.commit()

    return ChatResponse(response=response, model_used=request.model)


def get_user_chat_history(user_id: int, db: Session) -> list:
    messages = db.query(ChatMessage).filter(ChatMessage.user_id == user_id).order_by(ChatMessage.created_at).all()

    history = []
    for message in messages:
        history.append({
            "id": message.id,
            "user_id": message.user_id,
            "role": message.role,
            "content": message.content,
            "model_used": message.model_used,
            "created_at": message.created_at
        })

    return history