from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database.session import get_db
from app.models.models import User
from app.schemas.schemas import TokenPair, UserCreate, UserLogin
from app.utils.security import create_token, hash_password, verify_password

router = APIRouter()
settings = get_settings()


@router.post("/register", response_model=TokenPair)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter_by(email=payload.email).first():
        raise HTTPException(status_code=409, detail="Email already registered")
    user = User(name=payload.name, email=payload.email, password_hash=hash_password(payload.password))
    db.add(user)
    db.commit()
    return _tokens(user.id)


@router.post("/login", response_model=TokenPair)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter_by(email=payload.email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return _tokens(user.id)


def _tokens(user_id: str) -> TokenPair:
    return TokenPair(
        access_token=create_token(user_id, minutes=settings.access_token_minutes),
        refresh_token=create_token(user_id, days=settings.refresh_token_days),
    )

