"""add fields to posts table

Revision ID: 20827f95c757
Revises: 7224fdb20696
Create Date: 2027-01-01 03:44:30.220701

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '20827f95c757'
down_revision: Union[str, Sequence[str], None] = '7224fdb20696'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String, nullable=False))
    op.add_column("posts", sa.Column("created_at", sa.DateTime(timezone=True), nullable=False,server_default=sa.func.now()))
    op.add_column("posts", sa.Column("published", sa.Boolean, server_default="True", nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")
    pass
