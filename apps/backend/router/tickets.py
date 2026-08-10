from typing import Callable, List, Optional, TypeVar

from fastapi import APIRouter, HTTPException, status as http_status

from apps.backend.schemas.ticket import (
    Status,
    SummaryResponse,
    TicketCreate,
    TicketId,
    TicketRead,
    TicketStatusUpdate,
)
from apps.backend.services.ticket_service import (
    InvalidTicketStateError,
    TicketIdConflictError,
    TicketNotFoundError,
    TicketService,
)


T = TypeVar("T")


def _internal_state_error(_: InvalidTicketStateError) -> HTTPException:
    return HTTPException(
        status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Invalid internal ticket state",
    )


def _call_service(
    operation: Callable[[], T],
    *,
    not_found_detail: str = "Ticket not found",
) -> T:
    """Translate documented domain failures at the HTTP adapter seam."""
    try:
        return operation()
    except TicketNotFoundError as error:
        raise HTTPException(
            status_code=http_status.HTTP_404_NOT_FOUND,
            detail=str(error) or not_found_detail,
        ) from error
    except TicketIdConflictError as error:
        raise HTTPException(
            status_code=http_status.HTTP_409_CONFLICT,
            detail=str(error) or "Unable to allocate a ticket ID",
        ) from error
    except InvalidTicketStateError as error:
        raise _internal_state_error(error) from error


def create_ticket_router(service: TicketService) -> APIRouter:
    router = APIRouter(prefix="/api/tickets", tags=["tickets"])

    @router.post("", response_model=TicketRead, status_code=http_status.HTTP_201_CREATED)
    def create_ticket(payload: TicketCreate) -> TicketRead:
        return _call_service(lambda: service.create(payload))

    @router.get("", response_model=List[TicketRead])
    def list_tickets(status: Optional[Status] = None) -> List[TicketRead]:
        return _call_service(lambda: service.list(status))

    @router.get("/summary", response_model=SummaryResponse)
    def get_summary() -> SummaryResponse:
        return _call_service(service.summary)

    @router.get("/{ticket_id}", response_model=TicketRead)
    def get_ticket(ticket_id: TicketId) -> TicketRead:
        return _call_service(
            lambda: service.get(ticket_id),
            not_found_detail=f"Ticket {ticket_id} not found",
        )

    @router.patch("/{ticket_id}/status", response_model=TicketRead)
    def update_ticket_status(
        ticket_id: TicketId,
        payload: TicketStatusUpdate,
    ) -> TicketRead:
        return _call_service(
            lambda: service.update_status(ticket_id, payload.status),
            not_found_detail=f"Ticket {ticket_id} not found",
        )

    return router
