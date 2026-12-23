"""Tests for the in-memory ticket store."""

from app.crud.ticket import TicketStore
from app.schemas.ticket import TicketCreate, TicketUpdate


def test_create_and_filter_tickets():
    store = TicketStore()
    first = store.create(TicketCreate(subject="Laptop issue", priority="high"))
    store.create(TicketCreate(subject="Printer issue"))

    assert first.id == 1
    assert first.status == "open"
    assert store.list(priority="high") == [first]


def test_update_and_delete_ticket():
    store = TicketStore()
    ticket = store.create(TicketCreate(subject="Network issue"))
    updated = store.update(ticket.id, TicketUpdate(status="resolved"))

    assert updated is not None
    assert updated.status == "resolved"
    assert store.delete(ticket.id) is True
    assert store.get(ticket.id) is None
    assert store.delete(ticket.id) is False
