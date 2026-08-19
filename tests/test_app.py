import pytest
from unittest.mock import patch
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_get_inventory(client):
    assert client.get("/inventory").status_code == 200

def test_get_item_not_found(client):
    assert client.get("/inventory/999").status_code == 404

def test_create_item(client):
    response = client.post("/inventory", json={"name": "Juice"})
    assert response.status_code == 201

def test_update_item(client):
    response = client.patch("/inventory/1", json={"price": 5})
    assert response.status_code == 200

def test_delete_item(client):
    created = client.post("/inventory", json={"name": "Temp"})
    item_id = created.get_json()["id"]
    assert client.delete(f"/inventory/{item_id}").status_code == 204

@patch("app.requests.get")
def test_fetch_item(mock_get, client):
    mock_get.return_value.json.return_value = {"status": 1, "product": {"product_name": "Mock", "brands": "MockBrand"}}
    response = client.post("/inventory/fetch", json={"barcode": "123"})
    assert response.status_code == 201