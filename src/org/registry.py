"""Filesystem-backed target registry; standard-library only."""
from __future__ import annotations
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,62}$")
EVIDENCE_LEVELS = {"VERIFIED", "DOCUMENTED", "INFERRED", "HYPOTHESIS", "UNKNOWN", "BLOCKED"}

class RegistryError(ValueError):
    """Invalid registry operation."""

def default_registry() -> Path:
    return Path.cwd() / ".org" / "targets"

def validate_slug(slug: str) -> None:
    if not SLUG_RE.fullmatch(slug):
        raise RegistryError("Target ID must be 2-63 lowercase letters, numbers, or hyphens.")

def target_path(slug: str, registry: Path | None = None) -> Path:
    validate_slug(slug)
    return (registry or default_registry()) / f"{slug}.json"

def new_target(slug: str, title: str | None = None, registry: Path | None = None) -> dict[str, Any]:
    path = target_path(slug, registry)
    if path.exists():
        raise RegistryError(f"Target already exists: {slug}")
    now = datetime.now(timezone.utc).isoformat()
    record = {
        "schema_version": "1.0", "id": slug,
        "title": title or slug.replace("-", " ").title(), "status": "proposed",
        "created_at": now, "updated_at": now, "research_question": "",
        "scope": {"in_scope": [], "out_of_scope": []}, "sources": [],
        "capabilities": [],
        "implementation": {"approach": "", "status": "not_started", "notes": []},
        "validation": {"status": "not_run", "checks": [], "known_limitations": []},
        "release_review": {"security_reviewed": False, "license_reviewed": False, "privacy_reviewed": False},
        "notes": []
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return record

def load_target(slug: str, registry: Path | None = None) -> dict[str, Any]:
    path = target_path(slug, registry)
    if not path.is_file():
        raise RegistryError(f"Target not found: {slug}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        raise RegistryError(f"Cannot read target record {slug}: {exc}") from exc
    if not isinstance(data, dict):
        raise RegistryError(f"Target record {slug} must be a JSON object.")
    return data

def list_targets(registry: Path | None = None) -> list[dict[str, Any]]:
    root = registry or default_registry()
    if not root.exists():
        return []
    items = []
    for path in sorted(root.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                items.append(data)
        except (json.JSONDecodeError, OSError):
            continue
    return items

def validate_target(record: dict[str, Any]) -> list[str]:
    errors = []
    for field in ("schema_version", "id", "title", "status", "research_question", "sources", "capabilities"):
        if field not in record:
            errors.append(f"Missing required field: {field}")
    try:
        validate_slug(str(record.get("id", "")))
    except RegistryError as exc:
        errors.append(str(exc))
    if not isinstance(record.get("sources", []), list):
        errors.append("Field 'sources' must be a list.")
    else:
        for i, source in enumerate(record.get("sources", [])):
            if not isinstance(source, dict):
                errors.append(f"Source {i} must be an object.")
                continue
            for field in ("title", "url", "accessed_at", "evidence_level"):
                if not source.get(field):
                    errors.append(f"Source {i} is missing '{field}'.")
            level = source.get("evidence_level")
            if level and level not in EVIDENCE_LEVELS:
                errors.append(f"Source {i} has invalid evidence_level '{level}'.")
    if not isinstance(record.get("capabilities", []), list):
        errors.append("Field 'capabilities' must be a list.")
    return errors
