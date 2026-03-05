"""
Зависимости FastAPI для защищённых эндпоинтов: проверка initData.
"""
from fastapi import Header, HTTPException, status

from app.auth.telegram import validate_telegram_init_data


def require_telegram_init_data(
    x_telegram_init_data: str | None = Header(None, alias="X-Telegram-Init-Data"),
) -> str:
    """
    Зависимость: требует заголовок X-Telegram-Init-Data с валидной initData.
    Фронт передаёт window.Telegram.WebApp.initData в этом заголовке.
    """
    if not x_telegram_init_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Требуется заголовок X-Telegram-Init-Data",
        )
    if not validate_telegram_init_data(x_telegram_init_data):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверная или устаревшая initData",
        )
    return x_telegram_init_data
