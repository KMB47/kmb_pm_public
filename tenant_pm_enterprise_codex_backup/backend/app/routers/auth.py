from fastapi import APIRouter, HTTPException, status
from ..schemas import LoginRequest, Token
from ..auth import authenticate_demo_user, create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=Token)
async def login(payload: LoginRequest):
    ok = authenticate_demo_user(payload.email, payload.password)
    if not ok:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token(payload.email)
    return {"access_token": token, "token_type": "bearer"}
