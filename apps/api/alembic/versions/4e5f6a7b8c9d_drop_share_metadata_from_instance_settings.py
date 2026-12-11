"""drop the share-link preview metadata from instance settings

The fork's configurable Open Graph title and description for share links
(added in e5f6a7b8c9d0) is removed, matching upstream, which never had it.
That migration stays in history; this one undoes its columns.

Revision ID: 4e5f6a7b8c9d
Revises: 3d4e5f6a7b8c
Create Date: 2026-12-11
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "4e5f6a7b8c9d"
down_revision: Union[str, Sequence[str], None] = "3d4e5f6a7b8c"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_column("instance_settings", "share_metadata_description")
    op.drop_column("instance_settings", "share_metadata_title")


def downgrade() -> None:
    # Recreated exactly as e5f6a7b8c9d0 added them. The text an administrator
    # had set is not recoverable: every row gets the built-in defaults back.
    op.add_column(
        "instance_settings",
        sa.Column("share_metadata_title", sa.String(length=255), server_default="FreeFrame", nullable=False),
    )
    op.add_column(
        "instance_settings",
        sa.Column(
            "share_metadata_description",
            sa.Text(),
            server_default="Collaborative media review and approval platform",
            nullable=False,
        ),
    )
