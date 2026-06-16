from datetime import datetime

from sqlalchemy.orm import Session

from app.models.models import Conversation, Message
from app.rag.reranker import Reranker
from app.rag.retriever import HybridRetriever
from app.schemas.schemas import ChatResponse, SourceChunk
from app.services.safety import EMERGENCY_RESPONSE, SAFETY_NOTICE, is_emergency_query


class ChatService:
    def __init__(self) -> None:
        self.retriever = HybridRetriever()
        self.reranker = Reranker()

    def answer(self, db: Session, message: str, conversation_id: str | None = None) -> ChatResponse:
        conversation = self._conversation(db, conversation_id, message)
        db.add(Message(conversation_id=conversation.id, role="user", content=message))

        if is_emergency_query(message):
            answer = EMERGENCY_RESPONSE
            sources: list[SourceChunk] = []
            confidence = 1.0
        else:
            retrieved = self.retriever.retrieve(message)
            ranked = self.reranker.rerank(message, retrieved)
            sources = [SourceChunk(source=chunk.source, text=chunk.text, score=round(score, 4)) for chunk, score in ranked]
            answer = self._generate_answer(message, sources)
            confidence = round(max([source.score for source in sources], default=0.0), 2)

        db.add(Message(conversation_id=conversation.id, role="assistant", content=answer))
        db.commit()
        return ChatResponse(
            conversation_id=conversation.id,
            answer=answer,
            confidence=confidence,
            sources=sources,
            retrieved_chunks=sources,
            safety_notice=SAFETY_NOTICE,
            timestamp=datetime.utcnow(),
        )

    def _conversation(self, db: Session, conversation_id: str | None, message: str) -> Conversation:
        if conversation_id:
            conversation = db.get(Conversation, conversation_id)
            if conversation:
                return conversation
        title = message[:80].strip() or "New medical chat"
        conversation = Conversation(title=title)
        db.add(conversation)
        db.flush()
        return conversation

    def _generate_answer(self, question: str, sources: list[SourceChunk]) -> str:
        if not sources:
            return (
                "I don't have enough information in my medical knowledge base. "
                "Please consult a healthcare professional for diagnosis and treatment decisions."
            )
        context = " ".join(source.text for source in sources[:3])
        concise = context[:900].rsplit(" ", 1)[0]
        citation_list = ", ".join(sorted({source.source for source in sources}))
        return (
            f"{SAFETY_NOTICE}\n\n"
            f"Based on the retrieved medical context, here is the most relevant information for your question: "
            f"{concise}.\n\n"
            f"Sources: {citation_list}.\n\n"
            "Please consult a healthcare professional for diagnosis and treatment decisions."
        )

