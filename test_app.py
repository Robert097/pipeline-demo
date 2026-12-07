import pytest

from app import add, app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_add():
    assert add(2, 3) == 5


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.get_json()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_add_endpoint(client):
    response = client.get("/add/4/6")
    assert response.get_json()["result"] == 10
