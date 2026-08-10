from typing import List, Optional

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


def _internal_state_error(error: InvalidTicketStateError) -> HTTPException:
    return HTTPException(
        status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail=str(error) or "Invalid internal ticket state",
    )


def create_ticket_router(service: TicketService) -> APIRouter:
    router = APIRouter(prefix="/api/tickets", tags=["tickets"])

    @router.post("", response_model=TicketRead, status_code=http_status.HTTP_201_CREATED)
    def create_ticket(payload: TicketCreate) -> TicketRead:
        try:
            return service.create(payload)
        except TicketIdConflictError as error:
            raise HTTPException(
                status_code=http_status.HTTP_409_CONFLICT,
                detail=str(error) or "Unable to allocate a ticket ID",
            ) from error
        except InvalidTicketStateError as error:
            raise _internal_state_error(error) from error

    @router.get("", response_model=List[TicketRead])
    def list_tickets(status: Optional[Status] = None) -> List[TicketRead]:
        try:
            return service.list(status)
        except InvalidTicketStateError as error:
            raise _internal_state_error(error) from error

    @router.get("/summary", response_model=SummaryResponse)
    def get_summary() -> SummaryResponse:
        try:
            return service.summary()
        except InvalidTicketStateError as error:
            raise _internal_state_error(error) from error

    @router.get("/{ticket_id}", response_model=TicketRead)
    def get_ticket(ticket_id: TicketId) -> TicketRead:
        try:
            return service.get(ticket_id)
        except TicketNotFoundError as error:
            raise HTTPException(
                status_code=http_status.HTTP_404_NOT_FOUND,
                detail=str(error) or f"Ticket {ticket_id} not found",
            ) from error
        except InvalidTicketStateError as error:
            raise _internal_state_error(error) from error

    @router.patch("/{ticket_id}/status", response_model=TicketRead)
    def update_ticket_status(
        ticket_id: TicketId,
        payload: TicketStatusUpdate,
    ) -> TicketRead:
        try:
            return service.update_status(ticket_id, payload.status)
        except TicketNotFoundError as error:
            raise HTTPException(
                status_code=http_status.HTTP_404_NOT_FOUND,
                detail=str(error) or f"Ticket {ticket_id} not found",
            ) from error
        except InvalidTicketStateError as error:
            raise _internal_state_error(error) from error

    return router

