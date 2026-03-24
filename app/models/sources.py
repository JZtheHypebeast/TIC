"""Dataclass models for configured intelligence sources and profiles."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class SourceDefinition:
    """Represents one source record loaded from YAML config."""

    id: str
    name: str
    enabled: bool
    category_targets: tuple[str, ...]
    source_type: str
    priority: str
    region: str
    sector: str
    language: str
    collection_mode: str
    format: str
    url: str
    rss_url: str
    notes: str
    classification: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "SourceDefinition":
        """Build a source definition from raw dictionary data."""
        if "category_targets" in data:
            category_targets_raw = data.get("category_targets")
            if isinstance(category_targets_raw, list):
                category_targets = tuple(str(item).strip() for item in category_targets_raw if str(item).strip())
            elif isinstance(category_targets_raw, str):
                category_targets = tuple(part.strip() for part in category_targets_raw.split(",") if part.strip())
            else:
                category_targets = tuple()
        else:
            category_targets_csv = str(data.get("category_targets_csv", "")).strip()
            category_targets = tuple(part.strip() for part in category_targets_csv.split(",") if part.strip())
        return cls(
            id=str(data.get("id", "")).strip(),
            name=str(data.get("name", "")).strip(),
            enabled=bool(data.get("enabled", True)),
            category_targets=category_targets,
            source_type=str(data.get("source_type", "")).strip(),
            priority=str(data.get("priority", "")).strip(),
            region=str(data.get("region", "")).strip(),
            sector=str(data.get("sector", "")).strip(),
            language=str(data.get("language", "")).strip(),
            collection_mode=str(data.get("collection_mode", "")).strip(),
            format=str(data.get("format", "")).strip(),
            url=str(data.get("url", "")).strip(),
            rss_url=str(data.get("rss_url", "")).strip(),
            notes=str(data.get("notes", "")).strip(),
            classification=str(data.get("classification", "")).strip(),
        )


@dataclass(frozen=True)
class SourceProfile:
    """Represents source profile activation settings."""

    name: str
    description: str
    enabled_source_ids: tuple[str, ...]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "SourceProfile":
        """Build a profile model from raw dictionary data."""
        if "enabled_source_ids" in data:
            enabled_ids_raw = data.get("enabled_source_ids")
            if isinstance(enabled_ids_raw, list):
                enabled_source_ids = tuple(str(item).strip() for item in enabled_ids_raw if str(item).strip())
            elif isinstance(enabled_ids_raw, str):
                enabled_source_ids = tuple(part.strip() for part in enabled_ids_raw.split(",") if part.strip())
            else:
                enabled_source_ids = tuple()
        else:
            enabled_ids_csv = str(data.get("enabled_source_ids_csv", "")).strip()
            enabled_source_ids = tuple(part.strip() for part in enabled_ids_csv.split(",") if part.strip())
        return cls(
            name=str(data.get("name", "")).strip(),
            description=str(data.get("description", "")).strip(),
            enabled_source_ids=enabled_source_ids,
        )
