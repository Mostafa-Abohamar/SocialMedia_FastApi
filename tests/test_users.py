import pytest

from app import schemas
from jose import jwt
from app.config import settings


def test_root(client):
    res = client.get("/")
    assert res.json().get("message") == "Hello World!"
    assert res.status_code == 200


def test_create_user(client):
    email = "test1@mail.com"
    res = client.post("/users/", json={"email": email, "password": "123456"})
    assert res.status_code == 201
    new_user = schemas.UserResponse(**res.json())
    assert new_user.email == email


def test_login_use(client, test_user):
    res = client.post(
        "/login",
        data={"username": test_user["email"], "password": test_user["password"]},
    )
    login_res = schemas.Token(**res.json())
    payload = jwt.decode(
        login_res.access_token, settings.secret_key, [settings.algorithm]
    )
    id = payload.get("user_id")
    assert id == test_user["id"]
    assert login_res.token_type == "bearer"
    assert res.status_code == 200


@pytest.mark.parametrize(
    "username, password, status_code",
    [
        ("wrong@mail.com", "123456", 403),
        ("test1@mail.com", "12345", 401),
        (None, "12345", 422),
        ("test1@mail.com", None, 422),
    ],
)
def test_incorrect_login(client, username, password, status_code):
    res = client.post("/login", data={"username": username, "password": password})
    assert res.status_code == status_code
