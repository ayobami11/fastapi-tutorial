"""add foreign key to posts table

Revision ID: 8a4a8f5dc32a
Revises: f70951a99803
Create Date: 2025-11-29 08:20:31.994252

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "8a4a8f5dc32a"
down_revision: Union[str, Sequence[str], None] = "f70951a99803"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("user_id", sa.Integer(), nullable=False))
    op.create_foreign_key(
        "posts_users_fkey",
        source_table="posts",
        referent_table="users",
        local_cols=["user_id"],
        remote_cols=["id"],
        ondelete="CASCADE",
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint("posts_users_fkey", table_name="posts")
    op.drop_column("posts", "user_id")
    pass
