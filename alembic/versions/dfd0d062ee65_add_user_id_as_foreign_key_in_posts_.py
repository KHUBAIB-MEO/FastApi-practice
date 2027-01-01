"""Add user.id as Foreign Key in posts table

Revision ID: dfd0d062ee65
Revises: aefab0e908c0
Create Date: 2027-01-01 04:08:58.906850

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'dfd0d062ee65'
down_revision: Union[str, Sequence[str], None] = 'aefab0e908c0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts","user_id")
    pass
