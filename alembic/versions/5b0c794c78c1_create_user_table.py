"""create User table

Revision ID: 5b0c794c78c1
Revises: 20827f95c757
Create Date: 2027-01-01 04:00:21.080217

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5b0c794c78c1'
down_revision: Union[str, Sequence[str], None] = '20827f95c757'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("users", sa.Column("id", sa.Integer, nullable=False, primary_key=True), sa.Column("email", sa.String, nullable=False, unique=True), 
                    sa.Column("password", sa.String, nullable=False),sa.Column("created_at", sa.DateTime(timezone=True), nullable=False,server_default=sa.func.now()))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users")
    pass
