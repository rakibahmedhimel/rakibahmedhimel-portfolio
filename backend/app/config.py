from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str = "sqlite:///./portfolio.db"
    secret_key: str = "development-only-change-me"
    admin_email: str = "admin@example.com"
    admin_password: str = "change-me-now"
    frontend_origins: str = "http://localhost:5173"
    max_upload_mb: int = 10
    environment: str = "development"
    trusted_hosts: str = "localhost,127.0.0.1,testserver"
    media_provider: str = "local"
    cloudinary_url: str = ""
    cloudinary_folder: str = "portfolio"
    model_config = SettingsConfigDict(env_file=(".env","../.env"), extra="ignore")

@lru_cache
def get_settings(): return Settings()
