from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, selectinload

from app.database.session import get_db
from app.models.models import Conversation
from app.schemas.schemas import ChatRequest, ChatResponse, ConversationOut, FeedbackIn
from app.services.chat_service import ChatService

router = APIRouter()
service = ChatService()


@router.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest, db: Session = Depends(get_db)):
    return service.answer(db, payload.message, payload.conversation_id)


@router.get("/history", response_model=list[ConversationOut])
def history(db: Session = Depends(get_db)):
    return db.query(Conversation).options(selectinload(Conversation.messages)).order_by(Conversation.created_at.desc()).all()


@router.get("/conversation/{conversation_id}", response_model=ConversationOut)
def conversation(conversation_id: str, db: Session = Depends(get_db)):
    found = db.query(Conversation).options(selectinload(Conversation.messages)).filter_by(id=conversation_id).first()
    if not found:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return found


@router.delete("/conversation/{conversation_id}")
def delete_conversation(conversation_id: str, db: Session = Depends(get_db)):
    found = db.get(Conversation, conversation_id)
    if not found:
        raise HTTPException(status_code=404, detail="Conversation not found")
    db.delete(found)
    db.commit()
    return {"deleted": True}


@router.post("/feedback")
def feedback(payload: FeedbackIn):
    return {"status": "received", "conversation_id": payload.conversation_id}

