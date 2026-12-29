
"""baseline

Revision ID: 2c5042d80541
Revises:
Create Date: 2026-12-29
"""

from typing import Sequence, Union

revision: str = "2c5042d80541"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Baseline: existing database schema is already provisioned."""
    pass


def downgrade() -> None:
    """Baseline downgrade intentionally does not drop existing tables."""
    pass
