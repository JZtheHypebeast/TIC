"""Source adapter placeholders to keep source collection architecture modular."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class SourceAdapter:
    """Base adapter contract for one source type."""

    source_type: str

    def collect(self, source: dict[str, Any], config: dict[str, Any]) -> list[dict[str, Any]]:
        """Collect records for one source definition."""
        raise NotImplementedError


@dataclass(frozen=True)
class StubSourceAdapter(SourceAdapter):
    """No-op adapter used until live source collector is implemented."""

    def collect(self, source: dict[str, Any], config: dict[str, Any]) -> list[dict[str, Any]]:
        """Return deterministic empty payload for unimplemented collectors."""
        return []


@dataclass
class SourceAdapterRegistry:
    """Maps source types to adapter implementations."""

    adapters: dict[str, SourceAdapter]

    @classmethod
    def default(cls) -> "SourceAdapterRegistry":
        """Create default registry with stubs for known modes."""
        return cls(
            adapters={
                "rss": StubSourceAdapter(source_type="rss"),
                "advisory": StubSourceAdapter(source_type="advisory"),
                "publication": StubSourceAdapter(source_type="publication"),
                "web": StubSourceAdapter(source_type="web"),
                "web/publication": StubSourceAdapter(source_type="web/publication"),
                "advisory/web": StubSourceAdapter(source_type="advisory/web"),
                "publication/news": StubSourceAdapter(source_type="publication/news"),
                "rss/web": StubSourceAdapter(source_type="rss/web"),
                "web/news": StubSourceAdapter(source_type="web/news"),
                "structured": StubSourceAdapter(source_type="structured"),
            }
        )

    def get_adapter(self, source_type: str) -> SourceAdapter:
        """Return adapter for source type, falling back to a generic stub."""
        normalized = source_type.strip().lower()
        adapter = self.adapters.get(normalized)
        if adapter is not None:
            return adapter
        return StubSourceAdapter(source_type=normalized or "unknown")
