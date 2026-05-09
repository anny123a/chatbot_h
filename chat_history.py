from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from auth import get_current_user
from deps import get_db
from llm import generate_response
from models import ChatMessage, User
from schemas import ChatRequest, ChatResponse


router = APIRouter(tags=["chat"])


def save_message(
    db: Session,
    user_id: str,
    role: str,
    content: str,
    session_id: str | None = None,
):
    msg = ChatMessage(
        session_id=session_id or user_id,
        role=role,
        content=content,
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg


def get_chat_history(db: Session, user_id: str):
    return (
        db.query(ChatMessage)
        .filter(ChatMessage.session_id == user_id)
        .order_by(ChatMessage.timestamp)
        .all()
    )


def build_messages(history: list[ChatMessage], prompt: str) -> list[dict[str, str]]:
    messages = [{"role": msg.role, "content": msg.content} for msg in history]
    messages.append({"role": "user", "content": prompt})
    return messages


@router.post("/chat", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    history = get_chat_history(db, current_user.id)
    messages = build_messages(history, request.message)
    response_text = generate_response(messages)

    save_message(db, current_user.id, "user", request.message)
    save_message(db, current_user.id, "assistant", response_text)

    return {"response": response_text}
