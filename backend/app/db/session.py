"""
Подключение к PostgreSQL через asyncpg.
Используется при добавлении моделей и Alembic.
"""
from collections.abc import AsyncGenerator

import asyncpg

from app.config import settings

# Для asyncpg нужен URL без драйвера: postgresql://user:pass@host:5432/db
_db_url = settings.database_url.replace("postgresql+asyncpg://", "postgresql://", 1)

_pool: asyncpg.Pool | None = None


async def get_pool() -> asyncpg.Pool:
    """Глобальный пул соединений (создаётся при первом запросе)."""
    global _pool
    if _pool is None:
        _pool = await asyncpg.create_pool(
            _db_url,
            min_size=1,
            max_size=10,
            command_timeout=60,
        )
    return _pool


async def close_pool() -> None:
    """Закрыть пул при остановке приложения."""
    global _pool
    if _pool is not None:
        await _pool.close()
        _pool = None


async def get_db() -> AsyncGenerator[asyncpg.Connection, None]:
    """Зависимость FastAPI: соединение из пула для запроса."""
    pool = await get_pool()
    async with pool.acquire() as conn:
        yield conn
