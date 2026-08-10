from concurrent.futures import ThreadPoolExecutor

import pytest

from apps.backend.schemas.ticket import Status
from apps.backend.services.ticket_service import (
    TicketIdConflictError,
    TicketNotFoundError,
    TicketService,
)
from tests.helpers import seed_tickets, ticket, valid_create_model


def summary_dict(service: TicketService) -> dict:
    return service.summary().model_dump(mode="json", by_alias=True)


def test_ut_009_create_first_ticket_from_empty_state() -> None:
    service = TicketService([])

    created = service.create(valid_create_model())

    assert created.id == "TKT-001"
    assert created.status == Status.OPEN
    assert [item.id for item in service.list()] == ["TKT-001"]
    assert summary_dict(service) == {"Open": 1, "In Progress": 0, "Resolved": 0}


def test_ut_010_create_after_seed_data() -> None:
    service = TicketService(seed_tickets())

    created = service.create(valid_create_model())

    assert created.id == "TKT-004"
    assert created.status == Status.OPEN
    assert [item.id for item in service.list()] == [
        "TKT-001",
        "TKT-002",
        "TKT-003",
        "TKT-004",
    ]


def test_ut_011_next_id_uses_highest_existing_number() -> None:
    service = TicketService([ticket("TKT-001"), ticket("TKT-003")])

    created = service.create(valid_create_model(priority="Low", category="Software"))

    assert created.id == "TKT-004"
    assert [item.id for item in service.list()] == ["TKT-001", "TKT-003", "TKT-004"]


def test_ut_012_id_exhaustion_does_not_mutate_state() -> None:
    service = TicketService([ticket("TKT-999")])
    before_list = service.list()
    before_summary = summary_dict(service)

    with pytest.raises(TicketIdConflictError):
        service.create(valid_create_model(category="Hardware", priority="High"))

    assert service.list() == before_list
    assert summary_dict(service) == before_summary


def test_ut_013_service_copies_input_and_output_state() -> None:
    initial = [ticket("TKT-001")]
    service = TicketService(initial)
    initial.append(ticket("TKT-002"))

    first_snapshot = service.list()
    first_snapshot.append(ticket("TKT-003"))

    assert [item.id for item in service.list()] == ["TKT-001"]


def test_ut_014_service_instances_do_not_share_state() -> None:
    service_a = TicketService([])
    service_b = TicketService([])

    service_a.create(valid_create_model())

    assert [item.id for item in service_a.list()] == ["TKT-001"]
    assert service_b.list() == []
    assert summary_dict(service_b) == {"Open": 0, "In Progress": 0, "Resolved": 0}


def test_ut_015_list_and_filter_by_each_status() -> None:
    service = TicketService(seed_tickets())

    assert [item.id for item in service.list()] == ["TKT-001", "TKT-002", "TKT-003"]
    assert [item.id for item in service.list(Status.OPEN)] == ["TKT-001"]
    assert [item.id for item in service.list(Status.IN_PROGRESS)] == ["TKT-002"]
    assert [item.id for item in service.list(Status.RESOLVED)] == ["TKT-003"]


def test_ut_016_filter_without_matches_returns_empty_list() -> None:
    service = TicketService([ticket("TKT-001", "Open")])

    assert service.list(Status.RESOLVED) == []
    assert [item.id for item in service.list()] == ["TKT-001"]


def test_ut_017_get_existing_ticket() -> None:
    service = TicketService(seed_tickets())

    found = service.get("TKT-002")

    assert found.model_dump(mode="json") == seed_tickets()[1].model_dump(mode="json")


def test_ut_018_get_missing_ticket_does_not_create_data() -> None:
    service = TicketService(seed_tickets())
    before = service.list()

    with pytest.raises(TicketNotFoundError):
        service.get("TKT-999")

    assert service.list() == before


@pytest.mark.parametrize(
    ("start_status", "end_status"),
    [
        (Status.OPEN, Status.IN_PROGRESS),
        (Status.IN_PROGRESS, Status.RESOLVED),
        (Status.RESOLVED, Status.OPEN),
    ],
)
def test_ut_019_update_all_valid_transitions(
    start_status: Status,
    end_status: Status,
) -> None:
    original = ticket("TKT-001", start_status.value)
    service = TicketService([original])

    updated = service.update_status("TKT-001", end_status)

    assert updated.status == end_status
    assert updated.model_dump(exclude={"status"}) == original.model_dump(exclude={"status"})


def test_ut_020_same_status_update_is_idempotent() -> None:
    original = ticket("TKT-001", "Open")
    service = TicketService([original])
    before_summary = summary_dict(service)

    updated = service.update_status("TKT-001", Status.OPEN)

    assert updated == original
    assert summary_dict(service) == before_summary


def test_ut_021_update_missing_ticket_does_not_mutate_state() -> None:
    service = TicketService(seed_tickets())
    before_list = service.list()
    before_summary = summary_dict(service)

    with pytest.raises(TicketNotFoundError):
        service.update_status("TKT-999", Status.RESOLVED)

    assert service.list() == before_list
    assert summary_dict(service) == before_summary


def test_ut_022_summary_tracks_create_and_update() -> None:
    service = TicketService(seed_tickets())

    assert summary_dict(service) == {"Open": 1, "In Progress": 1, "Resolved": 1}
    created = service.create(valid_create_model())
    assert summary_dict(service) == {"Open": 2, "In Progress": 1, "Resolved": 1}
    service.update_status(created.id, Status.RESOLVED)
    assert summary_dict(service) == {"Open": 1, "In Progress": 1, "Resolved": 2}
    assert sum(summary_dict(service).values()) == 4


def test_ut_023_concurrent_creates_have_unique_ids() -> None:
    service = TicketService([])

    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(service.create, valid_create_model()) for _ in range(10)]
        created = [future.result() for future in futures]

    ids = [item.id for item in created]
    assert len(set(ids)) == 10
    assert all(item_id.startswith("TKT-") and len(item_id) == 7 for item_id in ids)
    assert len(service.list()) == 10
    assert summary_dict(service) == {"Open": 10, "In Progress": 0, "Resolved": 0}


def test_ut_024_concurrent_updates_keep_summary_consistent() -> None:
    service = TicketService([ticket("TKT-001", "Open")])

    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [
            executor.submit(service.update_status, "TKT-001", Status.IN_PROGRESS),
            executor.submit(service.update_status, "TKT-001", Status.RESOLVED),
        ]
        for future in futures:
            future.result()

    final_ticket = service.get("TKT-001")
    final_summary = summary_dict(service)
    assert final_ticket.status in {Status.IN_PROGRESS, Status.RESOLVED}
    assert final_summary[final_ticket.status.value] == 1
    assert sum(final_summary.values()) == 1

