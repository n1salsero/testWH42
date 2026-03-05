"""Создание таблицы players и добавление 5 игроков

Revision ID: 001
Revises:
Create Date: 2025-03-05

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'players',
        sa.Column('id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('avatar_color', sa.String(7), nullable=True),
    )
    # Сиды: 5 игроков со случайными именами и разными цветами аватара
    op.execute(sa.text("""
        INSERT INTO players (name, avatar_color) VALUES
        ('Анна', '#3B82F6'),
        ('Борис', '#10B981'),
        ('Виктор', '#F59E0B'),
        ('Галина', '#EF4444'),
        ('Дмитрий', '#8B5CF6')
    """))


def downgrade() -> None:
    op.drop_table('players')
