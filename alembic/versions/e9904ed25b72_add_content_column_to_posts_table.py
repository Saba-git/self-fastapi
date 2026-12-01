"""add content column to posts table

Revision ID: e9904ed25b72
Revises: 0886b7d89939
Create Date: 2026-12-01 12:19:59.099441

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e9904ed25b72'
down_revision: Union[str, Sequence[str], None] = '0886b7d89939'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
