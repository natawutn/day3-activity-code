import pytest
from pydantic import ValidationError

from apps.backend.schemas.ticket import TicketCreate, TicketStatusUpdate
from tests.helpers import valid_create_payload


def test_ut_001_valid_ticket_create() -> None:
    model = TicketCreate(**valid_create_payload())

    assert model.model_dump(mode="json") == valid_create_payload()


@pytest.mark.parametrize("missing_field", ["title", "description", "category", "priority"])
def test_ut_002_missing_required_field(missing_field: str) -> None:
    payload = valid_create_payload()
    payload.pop(missing_field)

    with pytest.raises(ValidationError) as error:
        TicketCreate(**payload)

    assert missing_field in str(error.value)


@pytest.mark.parametrize("null_field", ["title", "description", "category", "priority"])
def test_ut_003_null_required_field(null_field: str) -> None:
    payload = valid_create_payload(**{null_field: None})

    with pytest.raises(ValidationError) as error:
        TicketCreate(**payload)

    assert null_field in str(error.value)


@pytest.mark.parametrize(
    ("field", "value"),
    [("title", ""), ("title", "   "), ("description", ""), ("description", "   ")],
)
def test_ut_004_blank_or_whitespace_text(field: str, value: str) -> None:
    with pytest.raises(ValidationError) as error:
        TicketCreate(**valid_create_payload(**{field: value}))

    assert field in str(error.value)


@pytest.mark.parametrize("category", ["hardware", "Hardware ", "Printer"])
def test_ut_005_category_is_strict(category: str) -> None:
    with pytest.raises(ValidationError) as error:
        TicketCreate(**valid_create_payload(category=category))

    assert "category" in str(error.value)


@pytest.mark.parametrize("priority", ["high", "High ", "Urgent"])
def test_ut_006_priority_is_strict(priority: str) -> None:
    with pytest.raises(ValidationError) as error:
        TicketCreate(**valid_create_payload(priority=priority))

    assert "priority" in str(error.value)


@pytest.mark.parametrize("status", ["in progress", "InProgress", "Resolved ", "Closed"])
def test_ut_007_status_is_strict(status: str) -> None:
    with pytest.raises(ValidationError) as error:
        TicketStatusUpdate(status=status)

    assert "status" in str(error.value)


def test_ut_008_create_ignores_id_and_status() -> None:
    model = TicketCreate(
        **valid_create_payload(id="TKT-999", status="Resolved")
    )

    assert model.model_dump(mode="json") == valid_create_payload()

