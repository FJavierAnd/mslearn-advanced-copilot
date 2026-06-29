from main import app
from fastapi.testclient import TestClient
import pytest

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_spain_cities():
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200
    assert response.json() == ["Seville"]


def test_spain_seville_july():
    response = client.get("/countries/Spain/Seville/July")
    assert response.status_code == 200
    assert response.json() == {"high": 98, "low": 69}


def test_spain_nonexistent_city():
    with pytest.raises(KeyError):
        client.get("/countries/Spain/Barcelona/July")