import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
from app.models.user import User
from app.auth import get_password_hash, create_access_token

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

@pytest.fixture
def test_user():
    db = TestingSessionLocal()
    user = User(
        username="testuser",
        email="test@example.com",
        hashed_password=get_password_hash("testpass123")
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    token = create_access_token(data={"sub": user.username})
    yield {"user": user, "token": token}
    db.close()

def test_create_volume_validation():
    response = client.post(
        "/api/auth/register",
        json={"username": "user1", "email": "user1@test.com", "password": "pass123"}
    )
    assert response.status_code == 201

    response = client.post(
        "/api/auth/login",
        json={"username": "user1", "password": "pass123"}
    )
    token = response.json()["access_token"]

    invalid_volume = {
        "name": "test-volume",
        "size_gb": 5,
        "performance_class": "gold",
        "protection_policy": "daily_snapshot",
        "environment": "dev"
    }

    response = client.post(
        "/api/volumes",
        json=invalid_volume,
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 422

def test_authentication_required():
    response = client.get("/api/volumes")
    assert response.status_code == 403

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
