from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str = "sqlite:///./storage_portal.db"
    FUSION_API_URL: str = "http://localhost:8001"

    class Config:
        env_file = ".env"

settings = Settings()
