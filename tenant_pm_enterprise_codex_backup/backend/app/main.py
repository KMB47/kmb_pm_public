from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .database import Base, engine
from .models import Lender
from .routers import auth as auth_router
from .routers import lenders as lenders_router

app = FastAPI(title="Tenant PM Enterprise API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.CORS_ORIGINS] if settings.CORS_ORIGINS != "*" else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables at startup (simple MVP)
Base.metadata.create_all(bind=engine)

@app.get("/health")
async def health():
    return {"status": "ok"}

app.include_router(auth_router.router)
app.include_router(lenders_router.router)
