from typing import Any, Dict, List, Optional

from fastapi import FastAPI

from apps.backend.router.tickets import create_ticket_router
from apps.backend.schemas.ticket import TicketCreate, TicketRead
from apps.backend.services.ticket_service import TicketService


def valid_create_payload(**overrides: Any) -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        "title": "Office Wi-Fi unavailable",
        "description": "Cannot connect to the office wireless network",
        "category": "Network",
        "priority": "High",
    }
    payload.update(overrides)
    return payload


def valid_create_model(**overrides: Any) -> TicketCreate:
    return TicketCreate(**valid_create_payload(**overrides))


def ticket(
    ticket_id: str,
    status: str = "Open",
    *,
    title: str = "Example issue",
    description: str = "Example issue description",
    category: str = "Hardware",
    priority: str = "High",
) -> TicketRead:
    return TicketRead(
        id=ticket_id,
        title=title,
        description=description,
        category=category,
        priority=priority,
        status=status,
    )


def seed_tickets() -> List[TicketRead]:
    return [
        ticket(
            "TKT-001",
            "Open",
            title="Laptop does not turn on",
            description="Laptop does not respond when pressing the power button",
            category="Hardware",
            priority="High",
        ),
        ticket(
            "TKT-002",
            "In Progress",
            title="Unable to install software",
            description="Required software installation does not complete",
            category="Software",
            priority="Medium",
        ),
        ticket(
            "TKT-003",
            "Resolved",
            title="Reset account password",
            description="User needs a password reset for the organization account",
            category="Account",
            priority="Low",
        ),
    ]


def build_test_app(service: Optional[TicketService] = None) -> FastAPI:
    app = FastAPI(title="IT Ticket Tracker Test App")
    app.include_router(create_ticket_router(service or TicketService([])))
    return app

