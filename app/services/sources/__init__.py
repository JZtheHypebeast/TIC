"""Source adapter interfaces and placeholders for future collectors."""

from app.services.sources.adapters import SourceAdapter, SourceAdapterRegistry, StubSourceAdapter

__all__ = ["SourceAdapter", "SourceAdapterRegistry", "StubSourceAdapter"]
