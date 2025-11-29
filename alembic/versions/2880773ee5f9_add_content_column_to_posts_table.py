"""add content column to posts table

Revision ID: 2880773ee5f9
Revises: 2a10e957399a
Create Date: 2025-11-29 08:09:24.660552

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "2880773ee5f9"
down_revision: Union[str, Sequence[str], None] = "2a10e957399a"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")
    pass
