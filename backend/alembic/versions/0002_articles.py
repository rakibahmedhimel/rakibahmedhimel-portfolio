"""article publishing model"""
from alembic import op
import sqlalchemy as sa
revision="0002";down_revision="0001";branch_labels=None;depends_on=None
def upgrade():
    if sa.inspect(op.get_bind()).has_table("articles"): return
    op.create_table("articles",
        sa.Column("id",sa.Integer(),primary_key=True),sa.Column("title",sa.String(220),nullable=False),
        sa.Column("slug",sa.String(220),nullable=False,unique=True),sa.Column("excerpt",sa.Text(),nullable=False),
        sa.Column("content",sa.Text(),nullable=False),sa.Column("cover_image",sa.String(500),nullable=False,server_default=""),
        sa.Column("inline_images",sa.JSON(),nullable=False),sa.Column("category",sa.String(100),nullable=False),
        sa.Column("tags",sa.JSON(),nullable=False),sa.Column("reading_time",sa.Integer(),nullable=False),
        sa.Column("author",sa.String(120),nullable=False),sa.Column("published",sa.Boolean(),nullable=False),
        sa.Column("featured",sa.Boolean(),nullable=False),sa.Column("seo_title",sa.String(220),nullable=False,server_default=""),
        sa.Column("seo_description",sa.String(320),nullable=False,server_default=""),sa.Column("og_image",sa.String(500),nullable=False,server_default=""),
        sa.Column("order",sa.Integer(),nullable=False),sa.Column("created_at",sa.DateTime(timezone=True),server_default=sa.func.now()),
        sa.Column("updated_at",sa.DateTime(timezone=True),server_default=sa.func.now()))
    op.create_index("ix_articles_slug","articles",["slug"],unique=True);op.create_index("ix_articles_published","articles",["published"])
def downgrade():
    if sa.inspect(op.get_bind()).has_table("articles"):op.drop_table("articles")
