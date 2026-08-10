from typing import Optional

import pytest
from fastapi.testclient import TestClient

from apps.backend.main import create_app


def _ticket_count(seed_enabled: Optional[bool]) -> int:
    with TestClient(
        create_app(seed_enabled),
        raise_server_exceptions=False,
    ) as client:
        response = client.get("/api/tickets")
    assert response.status_code == 200
    return len(response.json())


def test_ut_025_explicit_seed_argument_overrides_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("IT_TICKET_SEED_DATA", "true")
    assert _ticket_count(False) == 0

    monkeypatch.setenv("IT_TICKET_SEED_DATA", "false")
    assert _ticket_count(True) == 3


@pytest.mark.parametrize(
    ("environment_value", "expected_count"),
    [
        ("true", 3),
        ("1", 3),
        ("yes", 3),
        ("on", 3),
        ("TrUe", 3),
        ("false", 0),
        ("0", 0),
        ("no", 0),
        ("off", 0),
        (None, 3),
    ],
)
def test_ut_026_environment_and_default_control_seed(
    monkeypatch: pytest.MonkeyPatch,
    environment_value: Optional[str],
    expected_count: int,
) -> None:
    if environment_value is None:
        monkeypatch.delenv("IT_TICKET_SEED_DATA", raising=False)
    else:
        monkeypatch.setenv("IT_TICKET_SEED_DATA", environment_value)

    assert _ticket_count(None) == expected_count


def test_ut_027_invalid_seed_environment_fails_configuration(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("IT_TICKET_SEED_DATA", "maybe")

    with pytest.raises(ValueError, match="IT_TICKET_SEED_DATA"):
        create_app(None)

