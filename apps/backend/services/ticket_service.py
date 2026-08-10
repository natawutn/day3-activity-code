from typing import List, Optional, Sequence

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
    """Contract skeleton for ticket operations.

    Business behavior is intentionally absent during the TDD Red phase.
    """

    def __init__(self, initial_tickets: Optional[Sequence[TicketRead]] = None) -> None:
        self._tickets = [
            ticket.model_copy(deep=True) for ticket in (initial_tickets or [])
        ]

    def create(self, ticket: TicketCreate) -> TicketRead:
        raise NotImplementedError("TicketService.create is not implemented")

    def list(self, status: Optional[Status] = None) -> List[TicketRead]:
        raise NotImplementedError("TicketService.list is not implemented")

    def get(self, ticket_id: str) -> TicketRead:
        raise NotImplementedError("TicketService.get is not implemented")

    def update_status(self, ticket_id: str, status: Status) -> TicketRead:
        raise NotImplementedError("TicketService.update_status is not implemented")

    def summary(self) -> SummaryResponse:
        raise NotImplementedError("TicketService.summary is not implemented")

