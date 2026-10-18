"""Configuration loading and access helpers."""

from __future__ import annotations

from dataclasses import dataclass
import json
import os
from pathlib import Path
from typing import Any

from app.core.source_registry import build_sources_runtime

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


def save_user_overrides(config_dir: Path, overrides: ConfigDict) -> None:
    """Persist local, non-secret user overrides without replacing other settings."""
    path = config_dir / "user.json"
    current: ConfigDict = {}
    if path.exists():
        parsed = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(parsed, dict):
            raise ValueError("Local user configuration must be a JSON object")
        current = parsed
    updated = _deep_merge(current, overrides)
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(updated, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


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
    if "." in value:
        try:
            return float(value)
        except ValueError:
            return value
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
    user_overrides = _load_user_overrides(config_dir / "user.json")
    combined = _deep_merge(combined, user_overrides)
    available_profiles = _list_profile_names(config_dir / "profiles")
    profile_name = _resolve_profile_name(combined, available_profiles)
    profile_path = config_dir / "profiles" / f"{profile_name}.yaml"
    combined = _deep_merge(combined, _load_yaml(profile_path))
    combined = _deep_merge(combined, user_overrides)
    combined["source_profile"] = _deep_merge(
        {
            "name": profile_name,
            "description": "",
        },
        combined.get("source_profile", {}) if isinstance(combined.get("source_profile"), dict) else {},
    )
    combined["runtime"] = _deep_merge(
        combined.get("runtime", {}) if isinstance(combined.get("runtime"), dict) else {},
        {
            "active_profile": profile_name,
            "available_profiles": available_profiles,
            "config_dir": str(config_dir),
        },
    )
    combined["sources_runtime"] = build_sources_runtime(
        config=combined,
        active_profile_name=profile_name,
        available_profiles=available_profiles,
    )
    return Settings(data=combined)


def _load_user_overrides(path: Path) -> ConfigDict:
    """Load optional per-install overrides stored locally in JSON."""
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict):
        raise ValueError(f"User config must contain a dictionary at top level: {path}")
    return data


def _load_fragment_configs(folder: Path) -> ConfigDict:
    """Load and merge all YAML files from a config fragment folder."""
    if not folder.exists() or not folder.is_dir():
        return {}

    merged: ConfigDict = {}
    for path in sorted(folder.glob("*.yaml")):
        merged = _deep_merge(merged, _load_yaml(path))
    return merged


def _list_profile_names(profiles_dir: Path) -> list[str]:
    """Return sorted source profile names found under config/profiles."""
    if not profiles_dir.exists() or not profiles_dir.is_dir():
        return []
    return sorted(path.stem for path in profiles_dir.glob("*.yaml"))


def _resolve_profile_name(config: ConfigDict, available_profiles: list[str]) -> str:
    """Resolve active profile name from environment and config defaults."""
    env_value = os.getenv("TIC_PROFILE", "").strip()
    if env_value and (not available_profiles or env_value in available_profiles):
        return env_value

    default_profile = str(config.get("profiles", {}).get("default", "standard"))
    if available_profiles and default_profile not in available_profiles:
        return available_profiles[0]
    return default_profile
