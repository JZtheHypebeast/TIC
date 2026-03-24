"""Helpers to resolve active source profile and enabled sources."""

from __future__ import annotations

from dataclasses import asdict
from typing import Any

from app.models.sources import SourceDefinition, SourceProfile


SUPPORTED_CATEGORIES = ("organizational_awareness", "articles", "geofeed")


def build_sources_runtime(
    *,
    config: dict[str, Any],
    active_profile_name: str,
    available_profiles: list[str],
) -> dict[str, Any]:
    """Build runtime source metadata used by CLI and future collectors."""
    source_registry = config.get("source_registry", {})
    raw_sources = source_registry.get("sources", []) if isinstance(source_registry, dict) else []
    sources: list[SourceDefinition] = []
    if isinstance(raw_sources, list):
        for item in raw_sources:
            if isinstance(item, dict):
                model = SourceDefinition.from_dict(item)
                if model.id:
                    sources.append(model)
    elif isinstance(raw_sources, dict):
        for source_id, item in raw_sources.items():
            if not isinstance(item, dict):
                continue
            payload = dict(item)
            if not payload.get("id"):
                payload["id"] = str(source_id)
            model = SourceDefinition.from_dict(payload)
            if model.id:
                sources.append(model)

    profile_block = config.get("source_profile", {})
    profile = SourceProfile.from_dict(profile_block if isinstance(profile_block, dict) else {})
    enabled_ids = set(profile.enabled_source_ids)
    use_profile_filter = bool(enabled_ids)

    enabled_sources: list[SourceDefinition] = []
    for source in sources:
        is_enabled = source.enabled
        if use_profile_filter:
            is_enabled = is_enabled and source.id in enabled_ids
        if is_enabled:
            enabled_sources.append(source)

    grouped: dict[str, list[str]] = {}
    category_sources: dict[str, list[str]] = {category: [] for category in SUPPORTED_CATEGORIES}
    stubbed_source_ids: list[str] = []

    for source in enabled_sources:
        group = source.classification or _classification_from_source_type(source.source_type)
        grouped.setdefault(group, []).append(source.id)
        for target in source.category_targets:
            if target in category_sources:
                category_sources[target].append(source.id)
        if not _has_live_collector_path(source):
            stubbed_source_ids.append(source.id)

    enabled_sources_short: list[dict[str, Any]] = []
    for source in enabled_sources:
        enabled_sources_short.append(
            {
                "id": source.id,
                "name": source.name,
                "classification": source.classification or _classification_from_source_type(source.source_type),
                "priority": source.priority,
                "category_targets": list(source.category_targets),
                "source_type": source.source_type,
                "collection_mode": source.collection_mode,
                "url": source.url,
                "rss_url": source.rss_url,
                "stubbed": source.id in stubbed_source_ids,
            }
        )

    return {
        "active_profile": active_profile_name,
        "profile_description": profile.description,
        "available_profiles": available_profiles,
        "enabled_source_ids": [source.id for source in enabled_sources],
        "enabled_sources_count": len(enabled_sources),
        "enabled_sources": enabled_sources_short,
        "source_groups": grouped,
        "category_sources": category_sources,
        "stubbed_source_ids": stubbed_source_ids,
        "profile": asdict(profile),
    }


def _classification_from_source_type(source_type: str) -> str:
    """Map source types to stable classification groups."""
    normalized = source_type.strip().lower()
    if normalized in {"advisory", "alerts_news", "alerts", "sector_specific"}:
        return "operational_alert_sources"
    if normalized in {"strategic_context", "strategic_report"}:
        return "strategic_context_sources"
    return "other_sources"


def _has_live_collector_path(source: SourceDefinition) -> bool:
    """Return True when source has a currently supported collection mode path."""
    # Profile source adapters are currently placeholder-only.
    # Keep explicit False so CLI/runtime metadata is honest until
    # source-specific collectors are implemented and wired in.
    _ = source
    return False
