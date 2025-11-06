import pytest
from fastapi.testclient import TestClient
from app.main import app, DB, Item

@pytest.fixture(autouse=True)
def clean_db():
    DB.clear()
    yield
    DB.clear()

client = TestClient(app)

def test_create_and_read_item():
    payload = {"name": "kettlebell", "quantity": 3}
    res = client.post("/items/1", json=payload)
    assert res.status_code == 201
    data = res.json()
    assert data["id"] == 1 and data["name"] == "kettlebell" and data["quantity"] == 3

    res2 = client.get("/items/1")
    assert res2.status_code == 200
    assert res2.json() == data

def test_duplicate_create_conflict():
    payload = {"name": "rope", "quantity": 1}
    assert client.post("/items/2", json=payload).status_code == 201
    assert client.post("/items/2", json=payload).status_code == 409

@pytest.mark.parametrize("qty", [0, 5, 10])
def test_update_item_parametrized(qty):
    client.post("/items/5", json={"name": "plate", "quantity": 1})
    res = client.put("/items/5", json={"name": "plate", "quantity": qty})
    assert res.status_code == 200
    assert res.json()["quantity"] == qty

def test_validation_error_negative_quantity():
    res = client.post("/items/7", json={"name": "band", "quantity": -1})
    assert res.status_code == 422  # pydantic validation

def test_delete_and_404():
    client.post("/items/9", json={"name": "mat", "quantity": 2})
    assert client.delete("/items/9").status_code == 204
    assert client.get("/items/9").status_code == 404
