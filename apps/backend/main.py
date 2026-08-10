import os
from typing import List, Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from apps.backend.router.tickets import create_ticket_router
from apps.backend.schemas.ticket import TicketRead
from apps.backend.services.ticket_service import TicketService


_ENABLED_VALUES = {"true", "1", "yes", "on"}
_DISABLED_VALUES = {"false", "0", "no", "off"}


def resolve_seed_data_enabled(explicit: Optional[bool] = None) -> bool:
    if explicit is not None:
        return explicit

    raw_value = os.getenv("IT_TICKET_SEED_DATA")
    if raw_value is None:
        return True

    normalized = raw_value.lower()
    if normalized in _ENABLED_VALUES:
        return True
    if normalized in _DISABLED_VALUES:
        return False
    raise ValueError("IT_TICKET_SEED_DATA must be a supported boolean value")


def build_seed_tickets() -> List[TicketRead]:
    return [
        TicketRead(
            id="TKT-001",
            title="Laptop does not turn on",
            description="Laptop does not respond when pressing the power button",
            category="Hardware",
            priority="High",
            status="Open",
        ),
        TicketRead(
            id="TKT-002",
            title="Unable to install software",
            description="Required software installation does not complete",
            category="Software",
            priority="Medium",
            status="In Progress",
        ),
        TicketRead(
            id="TKT-003",
            title="Reset account password",
            description="User needs a password reset for the organization account",
            category="Account",
            priority="Low",
            status="Resolved",
        ),
    ]


def create_app(seed_data_enabled: Optional[bool] = None) -> FastAPI:
    use_seed_data = resolve_seed_data_enabled(seed_data_enabled)
    initial_tickets = build_seed_tickets() if use_seed_data else []
    service = TicketService(initial_tickets)

    app = FastAPI(title="IT Ticket Tracker")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(create_ticket_router(service))
    return app
