"""add content colum to posts table

Revision ID: e76349458f26
Revises: 2c2fee0bb400
Create Date: 2026-12-02 21:45:54.358427

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "e76349458f26"
down_revision: Union[str, Sequence[str], None] = "2c2fee0bb400"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("posts", sa.Column("content", sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column("posts", "content")
    pass
