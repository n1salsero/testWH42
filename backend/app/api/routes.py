"""
Роуты API. Заглушки под сеансы настольных игр и бронирование столов.
"""
from fastapi import APIRouter, Depends

from app.auth.deps import require_telegram_init_data

router = APIRouter()


@router.get("/me")
def me(init_data: str = Depends(require_telegram_init_data)):
    """Пример защищённого эндпоинта: текущий пользователь (данные из initData разбираются на бэкенде при необходимости)."""
    return {"ok": True, "message": "Авторизация по Telegram initData успешна"}


# Заглушки под будущую логику
@router.get("/sessions")
def list_sessions(_: str = Depends(require_telegram_init_data)):
    """Список сеансов (заглушка)."""
    return {"sessions": []}


@router.get("/tables")
def list_tables(_: str = Depends(require_telegram_init_data)):
    """Список столов для бронирования (заглушка)."""
    return {"tables": []}
