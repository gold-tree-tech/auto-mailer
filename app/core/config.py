"""Application configuration using Pydantic Settings."""

from pydantic_settings import BaseSettings
from pydantic import Field, EmailStr


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = Field(default="Email Sender API")
    version: str = Field(default="1.0.0")

    # SMTP configuration
    smtp_server: str = Field(default="smtp.gmail.com", env="SMTP_SERVER")
    smtp_port: int = Field(default=465, env="SMTP_PORT")
    sender_email: EmailStr = Field(..., env="SENDER_EMAIL")
    app_password: str = Field(..., env="APP_PASSWORD")

    # Optional OpenAI
    openai_api_key: str | None = Field(default=None, env="OPENAI_API_KEY")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()


