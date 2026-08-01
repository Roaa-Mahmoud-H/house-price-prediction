"""Tests for the /health and /predict endpoints.

These tests require models/house_price.pkl (and ideally locations.json)
to already exist -- run the notebook first, or run
`python scripts/make_dummy_model.py` if you just want to test the API
shape before the real model is trained.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    # Using the context manager form triggers FastAPI's lifespan (startup/shutdown),
    # which is what actually loads the model into app.state.
    with TestClient(app) as c:
        yield c


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_happy_path(client):
    payload = {
        "location": "Whitefield",
        "carpet_area_sqft": 1200.0,
        "floor_num": 3,
        "bathroom": 2,
        "balcony": 1,
        "furnishing": "Semi-Furnished",
        "transaction": "Resale",
        "ownership": "Freehold",
        "facing": "East",
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert "predicted_price" in body
    assert isinstance(body["predicted_price"], float)


def test_predict_invalid_input(client):
    # Missing required fields + negative area -> should fail validation (422)
    payload = {
        "location": "Whitefield",
        "carpet_area_sqft": -10,  # invalid: must be > 0
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422
