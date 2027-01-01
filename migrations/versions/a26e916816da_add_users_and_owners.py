"""add users and owners

Revision ID: a26e916816da
Revises: bd6a8e811b47
Create Date: 2027-01-01 03:08:42.939052

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'a26e916816da'
down_revision = 'bd6a8e811b47'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('user',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('email', sa.String(length=254), nullable=False),
    sa.Column('password_hash', sa.String(length=256), nullable=False),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('email', name=op.f('uq_user_email'))
    )
    with op.batch_alter_table('bookmark', schema=None) as batch_op:
        batch_op.add_column(sa.Column('owner_id', sa.Integer(), nullable=True))
        batch_op.create_foreign_key(batch_op.f('fk_bookmark_owner_id_user'), 'user', ['owner_id'], ['id'])


def downgrade():
    with op.batch_alter_table('bookmark', schema=None) as batch_op:
        batch_op.drop_constraint(batch_op.f('fk_bookmark_owner_id_user'), type_='foreignkey')
        batch_op.drop_column('owner_id')

    op.drop_table('user')
