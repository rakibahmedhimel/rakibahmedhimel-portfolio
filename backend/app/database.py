from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.pool import StaticPool
from .config import get_settings
url=get_settings().database_url
if url.startswith("postgres://"):url="postgresql+psycopg2://"+url.removeprefix("postgres://")
elif url.startswith("postgresql://"):url="postgresql+psycopg2://"+url.removeprefix("postgresql://")
engine=create_engine(url,connect_args={"check_same_thread":False} if url.startswith("sqlite") else {},poolclass=StaticPool if url=="sqlite://" else None,pool_pre_ping=True)
SessionLocal=sessionmaker(bind=engine,autoflush=False,expire_on_commit=False)
class Base(DeclarativeBase): pass
def get_db():
    db=SessionLocal()
    try: yield db
    finally: db.close()
