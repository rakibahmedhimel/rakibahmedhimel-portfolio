import os,tempfile
os.environ["DATABASE_URL"]="sqlite://"
os.environ["SECRET_KEY"]="test-secret-that-is-long-enough"
import pytest
from fastapi.testclient import TestClient
from app.database import Base,engine,SessionLocal
from app.main import app
from app.models import AdminUser
from app.security import hash_password
@pytest.fixture(autouse=True)
def db_setup():
 Base.metadata.drop_all(engine);Base.metadata.create_all(engine)
 with SessionLocal() as db:db.add(AdminUser(email="admin@test.com",password_hash=hash_password("correct-password")));db.commit()
 yield
@pytest.fixture
def client():return TestClient(app,raise_server_exceptions=True)
@pytest.fixture
def auth(client):
 data=client.post("/api/v1/auth/login",json={"email":"admin@test.com","password":"correct-password"}).json()
 return {"Authorization":f"Bearer {data['access_token']}"}
