from __future__ import annotations

import importlib

import pytest
from fastapi.testclient import TestClient


@pytest.fixture()
def client():
    # Reload the module so each test starts with a clean in-memory store.
    from app import main as main_module

    importlib.reload(main_module)
    return TestClient(main_module.app)


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_list_items_empty(client):
    resp = client.get("/items")
    assert resp.status_code == 200
    assert resp.json() == []


def test_create_get_delete_item(client):
    # Create
    resp = client.post("/items", json={"name": "widget", "description": "a thing"})
    assert resp.status_code == 201
    created = resp.json()
    assert created["id"] >= 1
    assert created["name"] == "widget"
    assert created["description"] == "a thing"

    item_id = created["id"]

    # Get
    resp = client.get(f"/items/{item_id}")
    assert resp.status_code == 200
    assert resp.json() == created

    # List
    resp = client.get("/items")
    assert resp.status_code == 200
    assert resp.json() == [created]

    # Delete
    resp = client.delete(f"/items/{item_id}")
    assert resp.status_code == 204

    # Get after delete
    resp = client.get(f"/items/{item_id}")
    assert resp.status_code == 404


def test_get_missing_returns_404(client):
    resp = client.get("/items/999")
    assert resp.status_code == 404


def test_delete_missing_returns_404(client):
    resp = client.delete("/items/999")
    assert resp.status_code == 404


def test_create_validation_error(client):
    resp = client.post("/items", json={"name": ""})
    assert resp.status_code == 422
