"""create Votes table

Revision ID: aefab0e908c0
Revises: 5b0c794c78c1
Create Date: 2027-01-01 04:03:58.074600

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'aefab0e908c0'
down_revision: Union[str, Sequence[str], None] = '5b0c794c78c1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("votes", sa.Column("post_id", sa.Integer, sa.ForeignKey("posts.id",ondelete="CASCADE"), nullable=False, primary_key=True),
                    sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True, nullable=False)
                    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("votes")
    pass
