import pytest
from app import app
from inventory import inventory
from models import InventoryItem


@pytest.fixture
def client():
    app.testing = True
    return app.test_client()


@pytest.fixture(autouse=True)
def reset_inventory():
    inventory.clear()

    inventory.append(
        InventoryItem(1, "Milk", "Silk", 5.99, 20)
    )

    inventory.append(
        InventoryItem(2, "Bread", "Nature", 2.99, 15)
    )


def test_get_inventory(client):
    response = client.get("/inventory")

    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_get_single_item(client):
    response = client.get("/inventory/1")

    assert response.status_code == 200
    assert response.get_json()["name"] == "Milk"


def test_post_item(client):
    response = client.post(
        "/inventory",
        json={
            "name": "Eggs",
            "brand": "Farm",
            "price": 3.5,
            "stock": 10
        }
    )

    assert response.status_code == 201


def test_patch_item(client):
    response = client.patch(
        "/inventory/1",
        json={
            "price": 7.99
        }
    )

    assert response.status_code == 200
    assert response.get_json()["price"] == 7.99


def test_delete_item(client):
    response = client.delete("/inventory/1")

    assert response.status_code == 200