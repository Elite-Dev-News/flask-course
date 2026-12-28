"""create bookmark table

Revision ID: 31b02fb660b4
Revises: 
Create Date: 2026-12-28 03:09:48.826077

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '31b02fb660b4'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('bookmark',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('title', sa.String(length=200), nullable=False),
    sa.Column('url', sa.String(length=500), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )


def downgrade():
    op.drop_table('bookmark')
