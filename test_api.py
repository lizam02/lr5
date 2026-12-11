/*import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10


def test_get_user():
    response = requests.get(f"{BASE_URL}/users/1", timeout=TIMEOUT)

    assert response.status_code == 200

    user = response.json()
    assert isinstance(user, dict)
    assert user["id"] == 1
    assert user["name"] == "Leanne Graham"
    assert user["username"] == "Bret"
    assert user["email"] == "Sincere@april.biz"


def test_create_user():
    payload = {
        "name": "Liza",
        "username": "liza",
        "email": "liza@example.com"
    }

    response = requests.post(
        f"{BASE_URL}/users",
        json=payload,
        timeout=TIMEOUT
    )

    assert response.status_code == 201

    user = response.json()
    assert isinstance(user, dict)
    assert isinstance(user["id"], int)
    assert user["name"] == payload["name"]
    assert user["username"] == payload["username"]
    assert user["email"] == payload["email"]


def test_update_user():
    payload = {
        "id": 1,
        "name": "Liza",
        "username": "liza",
        "email": "liza@example.com"
    }

    response = requests.put(
        f"{BASE_URL}/users/1",
        json=payload,
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    user = response.json()
    assert isinstance(user, dict)
    assert user["id"] == 1
    assert user["name"] == payload["name"]
    assert user["username"] == payload["username"]
    assert user["email"] == payload["email"] 