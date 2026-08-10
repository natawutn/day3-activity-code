import os
from typing import Optional


_ENABLED_VALUES = {"true", "1", "yes", "on"}
_DISABLED_VALUES = {"false", "0", "no", "off"}


def resolve_seed_data_enabled(explicit: Optional[bool] = None) -> bool:
    """Resolve seed-data configuration with explicit values taking precedence."""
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
