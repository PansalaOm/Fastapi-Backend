"""HTTP tests for the service desk ticket endpoints."""

import pytest
from fastapi.testclient import TestClient

from app.api.routes.tickets import get_ticket_store
from app.crud.ticket import TicketStore
from app.main import app


@pytest.fixture
def client():
    store = TicketStore()
    app.dependency_overrides[get_ticket_store] = lambda: store
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_ticket_store, None)


def test_ticket_lifecycle(client):
    created = client.post("/api/tickets", json={"subject": "Laptop issue", "priority": "high"})
    assert created.status_code == 201
    ticket_id = created.json()["id"]

    updated = client.patch(f"/api/tickets/{ticket_id}", json={"status": "resolved"})
    assert updated.status_code == 200
    assert updated.json()["status"] == "resolved"
    assert len(client.get("/api/tickets?status=resolved").json()) == 1
    assert client.get(f"/api/tickets/{ticket_id}").status_code == 200
    assert client.delete(f"/api/tickets/{ticket_id}").status_code == 204
    assert client.get(f"/api/tickets/{ticket_id}").status_code == 404


@pytest.mark.parametrize("payload", [{"subject": "  "}, {"subject": "Issue", "priority": "urgent"}])
def test_invalid_ticket(client, payload):
    assert client.post("/api/tickets", json=payload).status_code == 422


def test_missing_ticket(client):
    assert client.patch("/api/tickets/99", json={"status": "closed"}).status_code == 404
    assert client.delete("/api/tickets/99").status_code == 404
