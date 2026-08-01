"""Upgrade schema, safely adopting databases created by pre-Alembic releases."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from alembic import command
from alembic.config import Config
from sqlalchemy import inspect
from app.database import engine

config=Config(str(Path(__file__).resolve().parents[1]/"alembic.ini"))
tables=set(inspect(engine).get_table_names())
if tables and "alembic_version" not in tables:
    expected={"admin_users","projects","site_sections","site_settings"}
    if not expected.issubset(tables):
        raise SystemExit("Existing database has an unknown partial schema; migration stopped safely.")
    command.stamp(config,"head")
command.upgrade(config,"head")
