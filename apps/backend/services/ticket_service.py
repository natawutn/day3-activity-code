from threading import RLock
from typing import List, Optional, Sequence

from pydantic import ValidationError

from apps.backend.schemas.ticket import (
    Status,
    SummaryResponse,
    TicketCreate,
    TicketRead,
)


class TicketNotFoundError(Exception):
    """Raised when a well-formed ticket ID does not exist."""


class TicketIdConflictError(Exception):
    """Raised when the service cannot allocate a unique ticket ID."""


class InvalidTicketStateError(Exception):
    """Raised when the in-memory state violates a documented invariant."""


class TicketService:
    """Manage isolated, in-memory ticket state."""

    def __init__(self, initial_tickets: Optional[Sequence[TicketRead]] = None) -> None:
        self._tickets = [self._snapshot(ticket) for ticket in (initial_tickets or [])]
        self._lock = RLock()

    def create(self, ticket: TicketCreate) -> TicketRead:
        with self._lock:
            self._validate_state()
            ticket_id = self._next_ticket_id()
            created = TicketRead(
                id=ticket_id,
                title=ticket.title,
                description=ticket.description,
                category=ticket.category,
                priority=ticket.priority,
                status=Status.OPEN,
            )
            self._tickets.append(created)
            return self._snapshot(created)

    def list(self, status: Optional[Status] = None) -> List[TicketRead]:
        with self._lock:
            self._validate_state()
            return [
                self._snapshot(ticket)
                for ticket in self._tickets
                if status is None or ticket.status == status
            ]

    def get(self, ticket_id: str) -> TicketRead:
        with self._lock:
            self._validate_state()
            index = self._ticket_index(ticket_id)
            return self._snapshot(self._tickets[index])

    def update_status(self, ticket_id: str, status: Status) -> TicketRead:
        with self._lock:
            self._validate_state()
            index = self._ticket_index(ticket_id)
            updated = self._tickets[index].model_copy(
                update={"status": status},
                deep=True,
            )
            self._tickets[index] = updated
            return self._snapshot(updated)

    def summary(self) -> SummaryResponse:
        with self._lock:
            self._validate_state()
            counts = {status: 0 for status in Status}
            for ticket in self._tickets:
                counts[ticket.status] += 1
            return SummaryResponse(
                open_count=counts[Status.OPEN],
                in_progress_count=counts[Status.IN_PROGRESS],
                resolved_count=counts[Status.RESOLVED],
            )

    def _next_ticket_id(self) -> str:
        """Allocate the next ID while the caller holds ``self._lock``."""
        highest_number = max(
            (int(existing.id.removeprefix("TKT-")) for existing in self._tickets),
            default=0,
        )
        if highest_number >= 999:
            raise TicketIdConflictError("Ticket ID limit TKT-999 has been reached")

        ticket_id = f"TKT-{highest_number + 1:03d}"
        if any(existing.id == ticket_id for existing in self._tickets):
            raise TicketIdConflictError(f"Ticket ID {ticket_id} already exists")
        return ticket_id

    def _ticket_index(self, ticket_id: str) -> int:
        """Locate a ticket while the caller holds ``self._lock``."""
        for index, ticket in enumerate(self._tickets):
            if ticket.id == ticket_id:
                return index
        raise TicketNotFoundError(f"Ticket {ticket_id} not found")

    @staticmethod
    def _snapshot(ticket: TicketRead) -> TicketRead:
        return ticket.model_copy(deep=True)

    def _validate_state(self) -> None:
        """Validate invariants while the caller holds ``self._lock``."""
        seen_ids = set()
        try:
            for ticket in self._tickets:
                validated = TicketRead.model_validate(ticket.model_dump())
                if validated.id in seen_ids:
                    raise InvalidTicketStateError(
                        f"Duplicate ticket ID in internal state: {validated.id}"
                    )
                seen_ids.add(validated.id)
        except (AttributeError, TypeError, ValidationError) as error:
            raise InvalidTicketStateError("Invalid internal ticket state") from error
