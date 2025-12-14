from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_register_user():
    response = client.post(
        "/api/auth/register",
        json={"email": "testuser@test.com", "password": "test123"}
    )
    assert response.status_code == 200


def test_login_user():
    response = client.post(
        "/api/auth/login",
        json={"email": "testuser@test.com", "password": "test123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_invalid_password():
    response = client.post(
        "/api/auth/login",
        json={"email": "testuser@test.com", "password": "wrong"}
    )
    assert response.status_code == 401
