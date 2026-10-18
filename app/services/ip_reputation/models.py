"""Shared immutable result types for IP reputation providers."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from types import MappingProxyType
from typing import Any, Mapping


def _freeze(value: Any) -> Any:
    """Recursively freeze JSON-compatible data for stable provider results."""
    if isinstance(value, dict):
        return MappingProxyType({key: _freeze(item) for key, item in value.items()})
    if isinstance(value, list):
        return tuple(_freeze(item) for item in value)
    return value


def _thaw(value: Any) -> Any:
    """Convert frozen result data back into ordinary JSON-compatible values."""
    if isinstance(value, Mapping):
        return {key: _thaw(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [_thaw(item) for item in value]
    return value


@dataclass(frozen=True, slots=True)
class ProviderResult:
    """Outcome and provider-specific fields from one lookup attempt.

    ``status`` is one of ``success``, ``missing_key``, ``not_found``,
    ``rate_limited``, ``http_error``, ``network_error``, or ``invalid_response``. ``data`` is
    recursively immutable; use :meth:`to_dict` when serializing it as JSON.
    """

    provider: str
    status: str
    checked_at: datetime
    data: Mapping[str, Any]
    error: str | None = None

    def __post_init__(self) -> None:
        if self.checked_at.tzinfo is None:
            raise ValueError("checked_at must be timezone-aware")
        object.__setattr__(self, "data", _freeze(dict(self.data)))

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-friendly representation of this result."""
        return {
            "provider": self.provider,
            "status": self.status,
            "checked_at": self.checked_at.isoformat(),
            "data": _thaw(self.data),
            "error": self.error,
        }
