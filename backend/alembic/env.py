"""
Alembic env: загрузка настроек и подключение к БД.
Когда появятся модели SQLAlchemy, импортируйте Base.metadata для autogenerate.
"""
from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine
from sqlalchemy import pool

from app.config import settings

config = context.config
fileConfig(config.config_file_name, disable_existing_loggers=False)

# URL из настроек (для Alembic используем sync: postgresql:// без +asyncpg)
url = settings.database_url.replace("postgresql+asyncpg://", "postgresql://", 1)
config.set_main_option("sqlalchemy.url", url)

target_metadata = None  # После добавления Base.metadata укажите его здесь


def run_migrations_offline() -> None:
    """Миграции в offline-режиме (только генерирует SQL)."""
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Миграции в online-режиме."""
    connectable = create_engine(url, poolclass=pool.NullPool)
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
