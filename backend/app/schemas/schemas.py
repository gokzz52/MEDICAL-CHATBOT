from datetime import datetime
from typing import Literal

from pydantic import BaseModel, EmailStr, Field


class SourceChunk(BaseModel):
    source: str
    text: str
    score: float


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    conversation_id: str | None = None
    language: Literal["en", "ta"] = "en"


class ChatResponse(BaseModel):
    conversation_id: str
    answer: str
    confidence: float
    sources: list[SourceChunk]
    retrieved_chunks: list[SourceChunk]
    safety_notice: str
    timestamp: datetime


class MessageOut(BaseModel):
    id: str
    role: str
    content: str
    timestamp: datetime

    class Config:
        from_attributes = True


class ConversationOut(BaseModel):
    id: str
    title: str
    created_at: datetime
    messages: list[MessageOut] = []

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class FeedbackIn(BaseModel):
    conversation_id: str
    rating: int = Field(ge=1, le=5)
    comment: str | None = None

