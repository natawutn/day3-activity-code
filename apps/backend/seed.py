from typing import List

from apps.backend.schemas.ticket import TicketRead


def build_seed_tickets() -> List[TicketRead]:
    """Build fresh seed models for one application instance."""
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
