"""persist project media metadata"""
from alembic import op
import sqlalchemy as sa
revision="0003";down_revision="0002";branch_labels=None;depends_on=None
def upgrade():
    columns={c["name"] for c in sa.inspect(op.get_bind()).get_columns("project_media")}
    if "poster_url" not in columns:
        op.add_column("project_media",sa.Column("poster_url",sa.String(500),nullable=False,server_default=""))
def downgrade():
    columns={c["name"] for c in sa.inspect(op.get_bind()).get_columns("project_media")}
    if "poster_url" in columns:op.drop_column("project_media","poster_url")
