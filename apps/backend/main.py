from typing import Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from apps.backend.config import resolve_seed_data_enabled
from apps.backend.router.tickets import create_ticket_router
from apps.backend.seed import build_seed_tickets
from apps.backend.services.ticket_service import TicketService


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
