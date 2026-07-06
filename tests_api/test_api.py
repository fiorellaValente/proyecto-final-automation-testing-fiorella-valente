import pytest
import pytest_check as check
import requests

from config.settings import REQRES_BASE_URL


HEADERS = {
    "x-api-key": "pub_5bca5ffc8772df976fcf8970168a1ad219ad499c472afbba2f27085fa4b4ef7d"
}


@pytest.mark.api
@pytest.mark.smoke
def test_get_user():
    response = requests.get(
        f"{REQRES_BASE_URL}/users/2",
        headers=HEADERS
    )

    assert response.status_code == 200

    body = response.json()

    assert "data" in body
    assert body["data"]["id"] == 2
    assert response.elapsed.total_seconds() < 1


@pytest.mark.api
@pytest.mark.regression
def test_create_user():
    payload = {
        "name": "Jose",
        "email": "jose.montezuma@bue.edu.ar",
        "password": "12345*"
    }

    response = requests.post(
        f"{REQRES_BASE_URL}/users",
        headers=HEADERS,
        json=payload
    )

    data = response.json()

    assert response.status_code == 201

    check.equal(payload["email"].count("@"), 1)
    check.is_in("*", payload["password"])
    check.equal(data["name"], payload["name"])
    check.equal(data["email"], payload["email"])
    check.less(response.elapsed.total_seconds(), 1)


@pytest.mark.api
@pytest.mark.regression
def test_delete_user():
    response = requests.delete(
        f"{REQRES_BASE_URL}/users/2",
        headers=HEADERS
    )

    assert response.status_code == 204