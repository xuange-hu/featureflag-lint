"""Feature flag config model: normalize YAML/JSON flag configs."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path


class ConfigError(ValueError):
    """Raised when a flag config cannot be parsed."""


@dataclass
class Flag:
    name: str
    enabled: bool = False
    has_rollback: bool = False
    has_permissions: bool = False
    owner: str = ""
    last_modified: str = ""
    enabled_days: int = 0


@dataclass
class FlagConfig:
    path: str = ""
    flags: list = field(default_factory=list)
    raw: dict = field(default_factory=dict)


def _parse_date(s: str) -> date | None:
    try:
        return datetime.fromisoformat(s).date()
    except (ValueError, TypeError):
        return None


def _extract(data: dict) -> list[Flag]:
    flags = []
    for item in data.get("flags", []) or []:
        if not isinstance(item, dict) or "name" not in item:
            continue
        last_mod = str(item.get("last_modified", ""))
        enabled_days = 0
        if item.get("enabled") and last_mod:
            d = _parse_date(last_mod)
            if d:
                enabled_days = (date.today() - d).days
        flags.append(Flag(
            name=str(item["name"]),
            enabled=bool(item.get("enabled", False)),
            has_rollback=bool(item.get("rollback") or item.get("rollback_strategy")),
            has_permissions=bool(item.get("permissions") or item.get("access_control")),
            owner=str(item.get("owner", "")),
            last_modified=last_mod,
            enabled_days=enabled_days,
        ))
    return flags


def load(path: str | Path) -> FlagConfig:
    p = Path(path)
    if not p.exists():
        raise ConfigError(f"no such file: {p}")
    try:
        text = p.read_text(encoding="utf-8-sig")
    except OSError as exc:
        raise ConfigError(f"unreadable: {exc}") from exc
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        try:
            import yaml  # type: ignore

            data = yaml.safe_load(text)
        except ImportError as exc:
            raise ConfigError("file is neither JSON nor YAML (PyYAML not installed)") from exc
        except Exception as exc:
            raise ConfigError(f"malformed YAML: {exc}") from exc
    if not isinstance(data, dict):
        raise ConfigError("config root must be a mapping")
    flags = _extract(data)
    if not flags:
        raise ConfigError("no flags parsed")
    return FlagConfig(path=str(p), flags=flags)
