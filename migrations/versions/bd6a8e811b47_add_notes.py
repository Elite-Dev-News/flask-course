"""add notes

Revision ID: bd6a8e811b47
Revises: 31b02fb660b4
Create Date: 2026-12-28 03:10:11.023820

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'bd6a8e811b47'
down_revision = '31b02fb660b4'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('bookmark', schema=None) as batch_op:
        batch_op.add_column(sa.Column('notes', sa.Text(), nullable=True))


def downgrade():
    with op.batch_alter_table('bookmark', schema=None) as batch_op:
        batch_op.drop_column('notes')
