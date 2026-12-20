import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_status(client):
    response = client.get("/")

    assert response.status_code == 200


def test_default_name(client, monkeypatch):
    monkeypatch.delenv("NAME", raising=False)

    response = client.get("/")

    assert "Привет, студенты!" in response.get_data(as_text=True)


@pytest.mark.parametrize("name", ["Александр", "MLOps", "GitLab"])
def test_custom_name(client, monkeypatch, name):
    monkeypatch.setenv("NAME", name)

    response = client.get("/")

    assert f"Привет, {name}!" in response.get_data(as_text=True)


def test_unknown_route(client):
    response = client.get("/unknown")

    assert response.status_code == 404
