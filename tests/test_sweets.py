from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def get_auth_header():
    client.post(
        "/api/auth/register",
        json={"email": "admin@test.com", "password": "admin123"}
    )
    login = client.post(
        "/api/auth/login",
        json={"email": "admin@test.com", "password": "admin123"}
    )
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_add_sweet():
    headers = get_auth_header()
    response = client.post(
        "/api/sweets",
        headers=headers,
        json={
            "name": "Gulab Jamun",
            "category": "Indian",
            "price": 20,
            "quantity": 5
        }
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Gulab Jamun"


def test_list_sweets():
    headers = get_auth_header()
    response = client.get("/api/sweets", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_purchase_sweet():
    headers = get_auth_header()
    response = client.post("/api/sweets/1/purchase", headers=headers)
    assert response.status_code == 200


def test_search_sweets():
    headers = get_auth_header()
    response = client.get("/api/sweets/search?name=Gulab", headers=headers)
    assert response.status_code == 200

