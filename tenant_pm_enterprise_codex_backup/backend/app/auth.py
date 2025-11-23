from datetime import datetime, timedelta
from jose import jwt
from fastapi import HTTPException, status
from .config import settings

DEMO_EMAIL = "admin@example.com"
DEMO_PASSWORD = "admin123"

def authenticate_demo_user(email: str, password: str) -> bool:
    return email.lower() == DEMO_EMAIL and password == DEMO_PASSWORD

def create_access_token(subject: str, expires_minutes: int = 60 * 24) -> str:
    to_encode = {"sub": subject, "exp": datetime.utcnow() + timedelta(minutes=expires_minutes)}
    return jwt.encode(to_encode, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)

def decode_token(token: str) -> str:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        return payload.get("sub")
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
