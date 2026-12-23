"""HTTP endpoints for service desk tickets."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status

from app.crud.ticket import TicketStore
from app.schemas.ticket import Priority, TicketCreate, TicketOut, TicketStatus, TicketUpdate

router = APIRouter(prefix="/api/tickets", tags=["tickets"])
_store = TicketStore()


def get_ticket_store() -> TicketStore:
    return _store


Store = Annotated[TicketStore, Depends(get_ticket_store)]


@router.post("", response_model=TicketOut, status_code=status.HTTP_201_CREATED)
def create_ticket(data: TicketCreate, store: Store) -> TicketOut:
    return store.create(data)


@router.get("", response_model=list[TicketOut])
def list_tickets(
    store: Store, priority: Priority | None = None, status: TicketStatus | None = None
) -> list[TicketOut]:
    return store.list(priority=priority, status=status)


@router.get("/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int, store: Store) -> TicketOut:
    ticket = store.get(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.patch("/{ticket_id}", response_model=TicketOut)
def update_ticket(ticket_id: int, data: TicketUpdate, store: Store) -> TicketOut:
    ticket = store.update(ticket_id, data)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int, store: Store) -> Response:
    if not store.delete(ticket_id):
        raise HTTPException(status_code=404, detail="Ticket not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
