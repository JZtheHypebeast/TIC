"""Configuration loading and access helpers."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore[import-not-found]
except ModuleNotFoundError:  # pragma: no cover - fallback path
    yaml = None


ConfigDict = dict[str, Any]


def _deep_merge(base: ConfigDict, override: ConfigDict) -> ConfigDict:
    """Recursively merge dictionaries without mutating inputs."""
    merged: ConfigDict = dict(base)
    for key, value in override.items():
        current = merged.get(key)
        if isinstance(current, dict) and isinstance(value, dict):
            merged[key] = _deep_merge(current, value)
        else:
            merged[key] = value
    return merged


def _load_yaml(path: Path) -> ConfigDict:
    """Load a YAML file into a dictionary, returning empty dict when absent."""
    if not path.exists():
        return {}

    with path.open("r", encoding="utf-8") as file:
        raw = file.read()

    if yaml is not None:
        data = yaml.safe_load(raw) or {}
    else:
        data = _load_simple_yaml(raw)

    if not isinstance(data, dict):
        raise ValueError(f"YAML config must contain a dictionary at top level: {path}")
    return data


def _coerce_scalar(value: str) -> Any:
    """Convert simple YAML scalar strings to primitive Python values."""
    lower = value.lower()
    if lower == "true":
        return True
    if lower == "false":
        return False
    if value.isdigit():
        return int(value)
    try:
        if "." in value:
            return float(value)
    except ValueError:
        pass
    return value


def _load_simple_yaml(raw: str) -> ConfigDict:
    """Parse a minimal subset of YAML mappings used by default config files."""
    root: ConfigDict = {}
    stack: list[tuple[int, ConfigDict]] = [(0, root)]

    for raw_line in raw.splitlines():
        if not raw_line.strip() or raw_line.strip().startswith("#"):
            continue

        indent = len(raw_line) - len(raw_line.lstrip(" "))
        line = raw_line.strip()
        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        while stack and indent < stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]

        if value == "":
            child: ConfigDict = {}
            parent[key] = child
            stack.append((indent + 2, child))
        else:
            parent[key] = _coerce_scalar(value)

    return root


@dataclass(frozen=True)
class Settings:
    """Lightweight settings wrapper around loaded configuration data."""

    data: ConfigDict

    def get(self, key: str, default: Any = None) -> Any:
        """Read a top-level key from the settings dictionary."""
        return self.data.get(key, default)

    def app_name(self) -> str:
        """Return the configured application name."""
        return str(self.data.get("app", {}).get("name", "TIC"))

    def log_level(self) -> str:
        """Return the configured logging level."""
        return str(self.data.get("app", {}).get("log_level", "INFO")).upper()


def load_settings(config_dir: Path) -> Settings:
    """Load settings from default and optional development YAML files."""
    default_path = config_dir / "default.yaml"
    development_path = config_dir / "development.yaml"

    default_config = _load_yaml(default_path)
    development_config = _load_yaml(development_path)

    combined = _deep_merge(default_config, development_config)
    combined = _deep_merge(combined, _load_fragment_configs(config_dir / "categories"))
    combined = _deep_merge(combined, _load_fragment_configs(config_dir / "feeds"))
    combined = _deep_merge(combined, _load_fragment_configs(config_dir / "actors"))
    return Settings(data=combined)


def _load_fragment_configs(folder: Path) -> ConfigDict:
    """Load and merge all YAML files from a config fragment folder."""
    if not folder.exists() or not folder.is_dir():
        return {}

    merged: ConfigDict = {}
    for path in sorted(folder.glob("*.yaml")):
        merged = _deep_merge(merged, _load_yaml(path))
    return merged
