"""Filesystem-backed target registry; standard-library only."""
from __future__ import annotations

import json
import os
import re
import stat
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,62}$")
EVIDENCE_LEVELS = {"VERIFIED", "DOCUMENTED", "INFERRED", "HYPOTHESIS", "UNKNOWN", "BLOCKED"}
TARGET_STATUSES = {"proposed", "researching", "mapped", "implementation", "validated", "released", "blocked", "archived"}
MAX_RECORD_BYTES = 1_048_576


class RegistryError(ValueError):
    """Invalid registry operation."""


def default_registry() -> Path:
    return Path.cwd() / ".org" / "targets"


def validate_slug(slug: str) -> None:
    if not isinstance(slug, str) or not SLUG_RE.fullmatch(slug):
        raise RegistryError("Target ID must be 2-63 lowercase letters, numbers, or hyphens.")


def target_path(slug: str, registry: Path | None = None) -> Path:
    validate_slug(slug)
    return (registry or default_registry()) / f"{slug}.json"


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise RegistryError(f"Duplicate JSON object key in target record: {key!r}")
        result[key] = value
    return result


def _read_json(path: Path) -> dict[str, Any]:
    if path.is_symlink():
        raise RegistryError(f"Refusing to read a symbolic link: {path.name}")
    descriptor = -1
    try:
        flags = os.O_RDONLY
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        descriptor = os.open(path, flags)
        before = os.fstat(descriptor)
        if not stat.S_ISREG(before.st_mode):
            raise RegistryError(f"Target record {path.name} must be a regular file.")
        if before.st_size > MAX_RECORD_BYTES:
            raise RegistryError(f"Target record {path.name} exceeds {MAX_RECORD_BYTES} byte limit.")
        with os.fdopen(descriptor, "rb", closefd=True) as stream:
            descriptor = -1
            raw = stream.read(MAX_RECORD_BYTES + 1)
            after = os.fstat(stream.fileno())
        if len(raw) > MAX_RECORD_BYTES:
            raise RegistryError(f"Target record {path.name} exceeds {MAX_RECORD_BYTES} byte limit.")
        if (
            after.st_size != before.st_size
            or len(raw) != after.st_size
            or after.st_mtime_ns != before.st_mtime_ns
        ):
            raise RegistryError(f"Target record {path.name} changed while being read.")
        text = raw.decode("utf-8", errors="strict")
        data = json.loads(text, object_pairs_hook=_unique_object)
    except RegistryError:
        raise
    except (json.JSONDecodeError, UnicodeDecodeError, OSError) as exc:
        raise RegistryError(f"Cannot read target record {path.name}: {exc}") from exc
    finally:
        if descriptor >= 0:
            os.close(descriptor)
    if not isinstance(data, dict):
        raise RegistryError(f"Target record {path.name} must contain a JSON object.")
    return data


def new_target(slug: str, title: str | None = None, registry: Path | None = None) -> dict[str, Any]:
    path = target_path(slug, registry)
    if path.exists() or path.is_symlink():
        raise RegistryError(f"Target already exists: {slug}")
    now = datetime.now(timezone.utc).isoformat()
    record: dict[str, Any] = {
        "schema_version": "1.0",
        "id": slug,
        "title": title or slug.replace("-", " ").title(),
        "status": "proposed",
        "created_at": now,
        "updated_at": now,
        "research_question": "",
        "scope": {"in_scope": [], "out_of_scope": []},
        "sources": [],
        "capabilities": [],
        "implementation": {"approach": "", "status": "not_started", "notes": []},
        "validation": {"status": "not_run", "checks": [], "known_limitations": []},
        "release_review": {"security_reviewed": False, "license_reviewed": False, "privacy_reviewed": False},
        "notes": [],
    }
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.parent.is_symlink() or not path.parent.is_dir():
            raise RegistryError("Registry directory must be a real directory, not a symbolic link.")
        # O_EXCL makes creation atomic: concurrent creators cannot overwrite one another.
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        descriptor = os.open(path, flags, 0o600)
    except FileExistsError as exc:
        raise RegistryError(f"Target already exists: {slug}") from exc
    except OSError as exc:
        raise RegistryError(f"Cannot create target record {slug}: {exc}") from exc
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(record, indent=2) + "\n")
    except OSError as exc:
        try:
            path.unlink(missing_ok=True)
        except OSError:
            pass
        raise RegistryError(f"Cannot write target record {slug}: {exc}") from exc
    return record


def load_target(slug: str, registry: Path | None = None) -> dict[str, Any]:
    path = target_path(slug, registry)
    if path.is_symlink():
        raise RegistryError(f"Refusing to read a symbolic link: {path.name}")
    if not path.is_file():
        raise RegistryError(f"Target not found: {slug}")
    return _read_json(path)


def list_targets(registry: Path | None = None) -> list[dict[str, Any]]:
    root = registry or default_registry()
    if not root.exists():
        return []
    if not root.is_dir():
        raise RegistryError(f"Registry path is not a directory: {root}")
    items = []
    for path in sorted(root.glob("*.json")):
        if path.is_symlink():
            raise RegistryError(f"Refusing symbolic link in registry: {path.name}")
        if not path.is_file():
            continue
        items.append(_read_json(path))
    return items


def _is_iso_date(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def _valid_http_url(value: Any) -> bool:
    if not isinstance(value, str) or not value or value != value.strip() or any(char.isspace() for char in value):
        return False
    try:
        parsed = urlsplit(value)
        _ = parsed.port
        return parsed.scheme in {"http", "https"} and bool(parsed.hostname) and not parsed.username and not parsed.password
    except ValueError:
        return False


def validate_target(record: dict[str, Any]) -> list[str]:
    """Return all detectable dossier errors; an empty list means schema checks pass."""
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["Target record must be a JSON object."]

    required = ("schema_version", "id", "title", "status", "research_question", "sources", "capabilities")
    for field in required:
        if field not in record:
            errors.append(f"Missing required field: {field}")

    if record.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'.")
    try:
        validate_slug(record.get("id"))
    except RegistryError as exc:
        errors.append(str(exc))

    for field in ("title", "status", "research_question"):
        if field in record and (not isinstance(record[field], str) or not record[field].strip()):
            errors.append(f"Field '{field}' must be a non-empty string.")
    if not isinstance(record.get("status"), str) or record.get("status") not in TARGET_STATUSES:
        errors.append(f"Invalid target status: {record.get('status')!r}.")

    sources = record.get("sources", [])
    if not isinstance(sources, list):
        errors.append("Field 'sources' must be a list.")
    else:
        for index, source in enumerate(sources):
            if not isinstance(source, dict):
                errors.append(f"Source {index} must be an object.")
                continue
            for field in ("title", "url", "accessed_at", "evidence_level"):
                if not isinstance(source.get(field), str) or not source[field].strip():
                    errors.append(f"Source {index} is missing a non-empty '{field}'.")
            if not _valid_http_url(source.get("url")):
                errors.append(f"Source {index} URL must be an absolute HTTP(S) URL without embedded credentials.")
            if not _is_iso_date(source.get("accessed_at")):
                errors.append(f"Source {index} accessed_at must be an ISO 8601 calendar date (YYYY-MM-DD).")
            level = source.get("evidence_level")
            if not isinstance(level, str) or level not in EVIDENCE_LEVELS:
                errors.append(f"Source {index} has invalid evidence_level {level!r}.")

    capabilities = record.get("capabilities", [])
    if not isinstance(capabilities, list):
        errors.append("Field 'capabilities' must be a list.")
    else:
        for index, capability in enumerate(capabilities):
            if not isinstance(capability, dict):
                errors.append(f"Capability {index} must be an object.")
                continue
            for field in ("name", "description", "evidence_level", "validation_method"):
                if not isinstance(capability.get(field), str) or not capability[field].strip():
                    errors.append(f"Capability {index} is missing a non-empty '{field}'.")
            level = capability.get("evidence_level")
            if not isinstance(level, str) or level not in EVIDENCE_LEVELS:
                errors.append(f"Capability {index} has invalid evidence_level {level!r}.")

    scope = record.get("scope")
    if scope is not None:
        if not isinstance(scope, dict):
            errors.append("Field 'scope' must be an object.")
        else:
            for field in ("in_scope", "out_of_scope"):
                if field in scope and (not isinstance(scope[field], list) or any(not isinstance(x, str) for x in scope[field])):
                    errors.append(f"scope.{field} must be a list of strings.")

    for field in ("created_at", "updated_at"):
        if field in record and not isinstance(record[field], str):
            errors.append(f"Field '{field}' must be a string.")

    return errors
