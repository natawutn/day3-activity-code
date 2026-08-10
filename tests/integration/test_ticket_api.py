from concurrent.futures import ThreadPoolExecutor
from typing import Any, Dict, List, Optional

import pytest
from fastapi.testclient import TestClient

from apps.backend.main import create_app
from apps.backend.schemas.ticket import Status, SummaryResponse, TicketCreate, TicketRead
from apps.backend.services.ticket_service import InvalidTicketStateError, TicketService
from tests.helpers import build_test_app, seed_tickets, ticket, valid_create_payload


def client_for_seed(seed_enabled: bool) -> TestClient:
    return TestClient(
        create_app(seed_enabled),
        raise_server_exceptions=False,
    )


def client_for_service(service: TicketService) -> TestClient:
    return TestClient(
        build_test_app(service),
        raise_server_exceptions=False,
    )


def assert_validation_field(response: Any, field: str) -> None:
    assert response.status_code == 422
    assert "detail" in response.json()
    assert field in str(response.json()["detail"])


def test_it_001_create_ticket_without_seed() -> None:
    with client_for_seed(False) as client:
        response = client.post("/api/tickets", json=valid_create_payload())

    assert response.status_code == 201
    assert response.json() == {
        "id": "TKT-001",
        **valid_create_payload(),
        "status": "Open",
    }


def test_it_002_create_ticket_after_seed_data() -> None:
    with client_for_seed(True) as client:
        response = client.post("/api/tickets", json=valid_create_payload())
        listed = client.get("/api/tickets")

    assert response.status_code == 201
    assert response.json()["id"] == "TKT-004"
    assert response.json()["status"] == "Open"
    assert [item["id"] for item in listed.json()] == [
        "TKT-001",
        "TKT-002",
        "TKT-003",
        "TKT-004",
    ]


@pytest.mark.parametrize("missing_field", ["title", "description", "category", "priority"])
def test_it_003_create_rejects_missing_required_field(missing_field: str) -> None:
    payload = valid_create_payload()
    payload.pop(missing_field)

    with client_for_seed(False) as client:
        response = client.post("/api/tickets", json=payload)
        listed = client.get("/api/tickets")

    assert_validation_field(response, missing_field)
    assert listed.status_code == 200
    assert listed.json() == []


@pytest.mark.parametrize("null_field", ["title", "description", "category", "priority"])
def test_it_004_create_rejects_null_required_field(null_field: str) -> None:
    with client_for_seed(False) as client:
        response = client.post(
            "/api/tickets",
            json=valid_create_payload(**{null_field: None}),
        )
        listed = client.get("/api/tickets")

    assert_validation_field(response, null_field)
    assert listed.status_code == 200
    assert listed.json() == []


@pytest.mark.parametrize(
    ("field", "value"),
    [("title", ""), ("title", "   "), ("description", ""), ("description", "   ")],
)
def test_it_005_create_rejects_blank_or_whitespace_text(field: str, value: str) -> None:
    with client_for_seed(False) as client:
        response = client.post(
            "/api/tickets",
            json=valid_create_payload(**{field: value}),
        )
        listed = client.get("/api/tickets")
        summary = client.get("/api/tickets/summary")

    assert_validation_field(response, field)
    assert listed.status_code == 200
    assert listed.json() == []
    assert summary.status_code == 200
    assert summary.json() == {"Open": 0, "In Progress": 0, "Resolved": 0}


@pytest.mark.parametrize("category", ["hardware", "Hardware ", "Printer"])
def test_it_006_create_rejects_invalid_category(category: str) -> None:
    with client_for_seed(False) as client:
        response = client.post(
            "/api/tickets",
            json=valid_create_payload(category=category),
        )
        listed = client.get("/api/tickets")

    assert_validation_field(response, "category")
    assert listed.status_code == 200
    assert listed.json() == []


@pytest.mark.parametrize("priority", ["high", "High ", "Urgent"])
def test_it_007_create_rejects_invalid_priority(priority: str) -> None:
    with client_for_seed(False) as client:
        response = client.post(
            "/api/tickets",
            json=valid_create_payload(priority=priority),
        )
        listed = client.get("/api/tickets")

    assert_validation_field(response, "priority")
    assert listed.status_code == 200
    assert listed.json() == []


def test_it_008_create_ignores_client_id_and_status() -> None:
    with client_for_seed(False) as client:
        response = client.post(
            "/api/tickets",
            json=valid_create_payload(id="TKT-999", status="Resolved"),
        )

    assert response.status_code == 201
    assert response.json()["id"] == "TKT-001"
    assert response.json()["status"] == "Open"


def test_it_009_create_at_id_limit_returns_conflict_without_mutation() -> None:
    service = TicketService([ticket("TKT-999")])

    with client_for_service(service) as client:
        before_list = client.get("/api/tickets")
        before_summary = client.get("/api/tickets/summary")
        response = client.post("/api/tickets", json=valid_create_payload())
        after_list = client.get("/api/tickets")
        after_summary = client.get("/api/tickets/summary")

    assert before_list.status_code == 200
    assert before_summary.status_code == 200
    assert response.status_code == 409
    assert "detail" in response.json()
    assert after_list.json() == before_list.json()
    assert after_summary.json() == before_summary.json()


def test_it_010_list_returns_seed_data_in_order() -> None:
    with client_for_seed(True) as client:
        response = client.get("/api/tickets")

    assert response.status_code == 200
    assert [item["id"] for item in response.json()] == ["TKT-001", "TKT-002", "TKT-003"]
    assert all(
        set(item) == {"id", "title", "description", "category", "priority", "status"}
        for item in response.json()
    )


def test_it_011_list_without_seed_returns_empty_list() -> None:
    with client_for_seed(False) as client:
        response = client.get("/api/tickets")

    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.parametrize(
    ("status", "expected_id"),
    [("Open", "TKT-001"), ("In Progress", "TKT-002"), ("Resolved", "TKT-003")],
)
def test_it_012_filter_supports_each_status(status: str, expected_id: str) -> None:
    with client_for_seed(True) as client:
        response = client.get("/api/tickets", params={"status": status})

    assert response.status_code == 200
    assert [item["id"] for item in response.json()] == [expected_id]
    assert all(item["status"] == status for item in response.json())


def test_it_013_filter_supports_encoded_in_progress() -> None:
    with client_for_seed(True) as client:
        response = client.get("/api/tickets?status=In%20Progress")

    assert response.status_code == 200
    assert response.json() == [seed_tickets()[1].model_dump(mode="json")]


def test_it_014_filter_without_matches_returns_empty_list() -> None:
    service = TicketService([ticket("TKT-001", "Open")])

    with client_for_service(service) as client:
        response = client.get("/api/tickets", params={"status": "Resolved"})

    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.parametrize("status", ["Closed", "open", "InProgress", "Resolved "])
def test_it_015_filter_rejects_invalid_status_without_mutation(status: str) -> None:
    with client_for_seed(True) as client:
        before = client.get("/api/tickets")
        response = client.get("/api/tickets", params={"status": status})
        after = client.get("/api/tickets")

    assert_validation_field(response, "status")
    assert before.status_code == 200
    assert after.json() == before.json()


def test_it_016_omitting_filter_returns_all_tickets() -> None:
    with client_for_seed(True) as client:
        filtered = client.get("/api/tickets", params={"status": "Open"})
        unfiltered = client.get("/api/tickets")

    assert filtered.status_code == 200
    assert len(filtered.json()) == 1
    assert unfiltered.status_code == 200
    assert [item["id"] for item in unfiltered.json()] == ["TKT-001", "TKT-002", "TKT-003"]


def test_it_017_get_existing_ticket_by_id() -> None:
    with client_for_seed(True) as client:
        response = client.get("/api/tickets/TKT-002")

    assert response.status_code == 200
    assert response.json() == seed_tickets()[1].model_dump(mode="json")


@pytest.mark.parametrize("ticket_id", ["TKT-1", "TKT-000", "ABC-001", "TKT-1000"])
def test_it_018_get_rejects_malformed_ticket_id(ticket_id: str) -> None:
    with client_for_seed(True) as client:
        response = client.get(f"/api/tickets/{ticket_id}")
        listed = client.get("/api/tickets")

    assert_validation_field(response, "ticket_id")
    assert listed.status_code == 200
    assert [item["id"] for item in listed.json()] == ["TKT-001", "TKT-002", "TKT-003"]


def test_it_019_get_missing_ticket_returns_not_found() -> None:
    with client_for_seed(True) as client:
        response = client.get("/api/tickets/TKT-999")
        listed = client.get("/api/tickets")

    assert response.status_code == 404
    assert "detail" in response.json()
    assert listed.status_code == 200
    assert [item["id"] for item in listed.json()] == ["TKT-001", "TKT-002", "TKT-003"]


@pytest.mark.parametrize(
    ("start_status", "end_status"),
    [("Open", "In Progress"), ("In Progress", "Resolved"), ("Resolved", "Open")],
)
def test_it_020_update_supports_all_valid_transitions(
    start_status: str,
    end_status: str,
) -> None:
    original = ticket("TKT-001", start_status)
    service = TicketService([original])

    with client_for_service(service) as client:
        response = client.patch(
            "/api/tickets/TKT-001/status",
            json={"status": end_status},
        )

    assert response.status_code == 200
    assert response.json()["status"] == end_status
    assert {key: value for key, value in response.json().items() if key != "status"} == {
        key: value
        for key, value in original.model_dump(mode="json").items()
        if key != "status"
    }


def test_it_021_update_can_reopen_resolved_ticket() -> None:
    with client_for_seed(True) as client:
        response = client.patch(
            "/api/tickets/TKT-003/status",
            json={"status": "Open"},
        )
        fetched = client.get("/api/tickets/TKT-003")

    assert response.status_code == 200
    assert response.json()["status"] == "Open"
    assert fetched.status_code == 200
    assert fetched.json()["status"] == "Open"


def test_it_022_same_status_update_keeps_summary_unchanged() -> None:
    with client_for_seed(True) as client:
        before = client.get("/api/tickets/summary")
        response = client.patch(
            "/api/tickets/TKT-001/status",
            json={"status": "Open"},
        )
        after = client.get("/api/tickets/summary")

    assert before.status_code == 200
    assert response.status_code == 200
    assert response.json()["status"] == "Open"
    assert after.json() == before.json()


@pytest.mark.parametrize("status", ["Closed", "open", "InProgress", "Resolved "])
def test_it_023_update_rejects_invalid_status_without_mutation(status: str) -> None:
    with client_for_seed(True) as client:
        before_ticket = client.get("/api/tickets/TKT-001")
        before_summary = client.get("/api/tickets/summary")
        response = client.patch(
            "/api/tickets/TKT-001/status",
            json={"status": status},
        )
        after_ticket = client.get("/api/tickets/TKT-001")
        after_summary = client.get("/api/tickets/summary")

    assert_validation_field(response, "status")
    assert before_ticket.status_code == 200
    assert before_summary.status_code == 200
    assert after_ticket.json() == before_ticket.json()
    assert after_summary.json() == before_summary.json()


@pytest.mark.parametrize("ticket_id", ["TKT-1", "TKT-000", "ABC-001", "TKT-1000"])
def test_it_024_update_rejects_malformed_ticket_id(ticket_id: str) -> None:
    with client_for_seed(True) as client:
        before = client.get("/api/tickets")
        response = client.patch(
            f"/api/tickets/{ticket_id}/status",
            json={"status": "Resolved"},
        )
        after = client.get("/api/tickets")

    assert_validation_field(response, "ticket_id")
    assert before.status_code == 200
    assert after.json() == before.json()


def test_it_025_update_missing_ticket_returns_not_found_without_mutation() -> None:
    with client_for_seed(True) as client:
        before_list = client.get("/api/tickets")
        before_summary = client.get("/api/tickets/summary")
        response = client.patch(
            "/api/tickets/TKT-999/status",
            json={"status": "Resolved"},
        )
        after_list = client.get("/api/tickets")
        after_summary = client.get("/api/tickets/summary")

    assert response.status_code == 404
    assert "detail" in response.json()
    assert before_list.status_code == 200
    assert before_summary.status_code == 200
    assert after_list.json() == before_list.json()
    assert after_summary.json() == before_summary.json()


def test_it_026_summary_returns_seed_counts() -> None:
    with client_for_seed(True) as client:
        response = client.get("/api/tickets/summary")

    assert response.status_code == 200
    assert response.json() == {"Open": 1, "In Progress": 1, "Resolved": 1}


def test_it_027_summary_without_tickets_returns_zero_counts() -> None:
    with client_for_seed(False) as client:
        response = client.get("/api/tickets/summary")

    assert response.status_code == 200
    assert response.json() == {"Open": 0, "In Progress": 0, "Resolved": 0}


def test_it_028_create_is_visible_in_list_get_and_summary() -> None:
    payload = valid_create_payload(category="Account", priority="Medium")

    with client_for_seed(False) as client:
        created = client.post("/api/tickets", json=payload)
        assert created.status_code == 201
        ticket_id = created.json()["id"]
        listed = client.get("/api/tickets")
        fetched = client.get(f"/api/tickets/{ticket_id}")
        summary = client.get("/api/tickets/summary")

    assert listed.status_code == 200
    assert fetched.status_code == 200
    assert listed.json() == [created.json()]
    assert fetched.json() == created.json()
    assert summary.status_code == 200
    assert summary.json() == {"Open": 1, "In Progress": 0, "Resolved": 0}


def test_it_029_update_is_visible_across_read_endpoints() -> None:
    with client_for_seed(True) as client:
        updated = client.patch(
            "/api/tickets/TKT-001/status",
            json={"status": "Resolved"},
        )
        fetched = client.get("/api/tickets/TKT-001")
        listed = client.get("/api/tickets")
        open_tickets = client.get("/api/tickets", params={"status": "Open"})
        resolved_tickets = client.get("/api/tickets", params={"status": "Resolved"})
        summary = client.get("/api/tickets/summary")

    assert updated.status_code == 200
    assert fetched.status_code == 200
    assert listed.status_code == 200
    assert fetched.json()["status"] == "Resolved"
    assert next(item for item in listed.json() if item["id"] == "TKT-001")["status"] == "Resolved"
    assert "TKT-001" not in [item["id"] for item in open_tickets.json()]
    assert "TKT-001" in [item["id"] for item in resolved_tickets.json()]
    assert summary.json() == {"Open": 0, "In Progress": 1, "Resolved": 2}


def test_it_030_summary_is_independent_of_list_filter() -> None:
    with client_for_seed(True) as client:
        before = client.get("/api/tickets/summary")
        filtered = client.get("/api/tickets", params={"status": "Open"})
        after = client.get("/api/tickets/summary")

    assert before.status_code == 200
    assert filtered.status_code == 200
    assert len(filtered.json()) == 1
    assert before.json() == {"Open": 1, "In Progress": 1, "Resolved": 1}
    assert after.json() == before.json()


def test_it_031_app_instances_have_independent_state_and_seed_control() -> None:
    with client_for_seed(False) as client_a, client_for_seed(True) as client_b:
        created_a = client_a.post("/api/tickets", json=valid_create_payload())
        list_a = client_a.get("/api/tickets")
        list_b = client_b.get("/api/tickets")
        summary_a = client_a.get("/api/tickets/summary")
        summary_b = client_b.get("/api/tickets/summary")

    assert created_a.status_code == 201
    assert [item["id"] for item in list_a.json()] == ["TKT-001"]
    assert [item["id"] for item in list_b.json()] == ["TKT-001", "TKT-002", "TKT-003"]
    assert summary_a.json() == {"Open": 1, "In Progress": 0, "Resolved": 0}
    assert summary_b.json() == {"Open": 1, "In Progress": 1, "Resolved": 1}


def test_it_032_concurrent_create_requests_have_unique_ids() -> None:
    client = client_for_seed(False)

    try:
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [
                executor.submit(client.post, "/api/tickets", json=valid_create_payload())
                for _ in range(10)
            ]
            responses = [future.result() for future in futures]

        assert all(response.status_code == 201 for response in responses)
        ids = [response.json()["id"] for response in responses]
        listed = client.get("/api/tickets")
        summary = client.get("/api/tickets/summary")
    finally:
        client.close()

    assert len(set(ids)) == 10
    assert listed.status_code == 200
    assert len(listed.json()) == 10
    assert summary.json() == {"Open": 10, "In Progress": 0, "Resolved": 0}


class FailingSummaryService(TicketService):
    """Test adapter for the documented invalid-state error mode."""

    def summary(self) -> SummaryResponse:
        raise InvalidTicketStateError("Invalid internal ticket state")


def test_it_033_internal_state_error_maps_to_safe_500_response() -> None:
    with client_for_service(FailingSummaryService([])) as client:
        response = client.get("/api/tickets/summary")

    assert response.status_code == 500
    assert response.json() == {"detail": "Invalid internal ticket state"}
    assert "traceback" not in response.text.lower()

