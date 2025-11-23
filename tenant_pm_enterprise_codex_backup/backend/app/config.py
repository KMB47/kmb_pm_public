from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+psycopg2://app:app@db:5432/tenant_pm"
    JWT_SECRET: str = "devsecret"
    JWT_ALGORITHM: str = "HS256"
    CORS_ORIGINS: str = "*"

settings = Settings()
