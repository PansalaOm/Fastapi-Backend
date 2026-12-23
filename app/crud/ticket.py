"""In-memory ticket operations for the first service desk milestone."""

from datetime import datetime, timezone

from app.schemas.ticket import Priority, TicketCreate, TicketOut, TicketStatus, TicketUpdate


class TicketStore:
    """Store tickets for the lifetime of the application process."""

    def __init__(self) -> None:
        self._tickets: dict[int, TicketOut] = {}
        self._next_id = 1

    def create(self, data: TicketCreate) -> TicketOut:
        ticket = TicketOut(
            **data.model_dump(),
            id=self._next_id,
            status="open",
            created_at=datetime.now(timezone.utc),
        )
        self._tickets[ticket.id] = ticket
        self._next_id += 1
        return ticket

    def list(
        self, priority: Priority | None = None, status: TicketStatus | None = None
    ) -> list[TicketOut]:
        return [
            ticket
            for ticket in self._tickets.values()
            if (priority is None or ticket.priority == priority)
            and (status is None or ticket.status == status)
        ]

    def get(self, ticket_id: int) -> TicketOut | None:
        return self._tickets.get(ticket_id)

    def update(self, ticket_id: int, data: TicketUpdate) -> TicketOut | None:
        ticket = self.get(ticket_id)
        if ticket is None:
            return None
        updated = ticket.model_copy(update=data.model_dump(exclude_none=True))
        self._tickets[ticket_id] = updated
        return updated

    def delete(self, ticket_id: int) -> bool:
        return self._tickets.pop(ticket_id, None) is not None
