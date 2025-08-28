"""
Revision ID: a1b2c3d4e5f6
Revises: 0e670582c5be
Create Date: 2025-08-26 01:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'a1b2c3d4e5f6'
down_revision = '0e670582c5be'
branch_labels = None
depends_on = None

def upgrade():
    # Drop and recreate the foreign key with ON DELETE CASCADE
    op.drop_constraint('inventory_logs_chemical_id_fkey', 'inventory_logs', type_='foreignkey')
    op.create_foreign_key(
        'inventory_logs_chemical_id_fkey',
        'inventory_logs', 'chemicals',
        ['chemical_id'], ['id'],
        ondelete='CASCADE'
    )

def downgrade():
    op.drop_constraint('inventory_logs_chemical_id_fkey', 'inventory_logs', type_='foreignkey')
    op.create_foreign_key(
        'inventory_logs_chemical_id_fkey',
        'inventory_logs', 'chemicals',
        ['chemical_id'], ['id']
    )
