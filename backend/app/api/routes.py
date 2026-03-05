"""
Роуты API. Заглушки под сеансы настольных игр и бронирование столов.
"""
from fastapi import APIRouter, Depends

import asyncpg

from app.auth.deps import require_telegram_init_data
from app.db.session import get_db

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


@router.get("/players")
async def list_players(conn: asyncpg.Connection = Depends(get_db)):
    """Список игроков (публичный, для главной страницы)."""
    rows = await conn.fetch(
        "SELECT id, name, avatar_color FROM players ORDER BY id"
    )
    return [
        {"id": r["id"], "name": r["name"], "avatar_color": r["avatar_color"]}
        for r in rows
    ]
