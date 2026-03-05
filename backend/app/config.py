"""
Настройки приложения из переменных окружения.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # База данных
    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/miniapp"

    # Telegram Bot (для проверки initData)
    telegram_bot_token: str = ""

    # CORS — разрешённые источники (фронт и Telegram)
    cors_origins: list[str] = [
        "http://localhost:5173",
        "https://web.telegram.org",
    ]


settings = Settings()
