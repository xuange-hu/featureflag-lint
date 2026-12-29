"""Rules: FF001 stale flag, FF002 no rollback, FF003 no permissions,
FF004 flag explosion, FF005 no owner."""
from __future__ import annotations

from dataclasses import dataclass

from .model import FlagConfig


@dataclass
class Issue:
    rule: str
    severity: str
    message: str
    fix: str
    where: str = ""


def check_config(cfg: FlagConfig) -> list[Issue]:
    out: list[Issue] = []

    # FF001 — stale flag (enabled >90 days)
    for f in cfg.flags:
        if f.enabled and f.enabled_days > 90:
            out.append(Issue(
                "FF001", "high",
                f"flag '{f.name}' has been enabled {f.enabled_days} days with no recent activity",
                "clean up the flag or document why it is still on",
                cfg.path,
            ))

    # FF002 — no rollback strategy
    for f in cfg.flags:
        if f.enabled and not f.has_rollback:
            out.append(Issue(
                "FF002", "high",
                f"flag '{f.name}' has no rollback strategy",
                "add a kill switch or documented rollback procedure",
                cfg.path,
            ))

    # FF003 — no permission control
    for f in cfg.flags:
        if not f.has_permissions:
            out.append(Issue(
                "FF003", "medium",
                f"flag '{f.name}' has no permission control (anyone can toggle it)",
                "add access control to restrict who can toggle this flag",
                cfg.path,
            ))

    # FF004 — flag explosion (>100 flags)
    if len(cfg.flags) > 100:
        out.append(Issue(
            "FF004", "medium",
            f"total flag count {len(cfg.flags)} exceeds 100 (flag explosion)",
            "consolidate flags or implement flag lifecycle management",
            cfg.path,
        ))

    # FF005 — no owner
    for f in cfg.flags:
        if not f.owner:
            out.append(Issue(
                "FF005", "medium",
                f"flag '{f.name}' has no owner assigned",
                "assign an owner responsible for the flag's lifecycle",
                cfg.path,
            ))

    return out


RULES = [
    ("FF001", "high", "flag enabled >90 days with no recent activity (stale)"),
    ("FF002", "high", "flag has no rollback strategy"),
    ("FF003", "medium", "flag has no permission control"),
    ("FF004", "medium", "total flag count exceeds 100 (flag explosion)"),
    ("FF005", "medium", "flag has no owner assigned"),
]
