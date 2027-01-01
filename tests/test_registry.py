import json

import pytest

from org.registry import RegistryError, list_targets, load_target, new_target, validate_target


def source(**overrides):
    item = {
        "title": "Official specification",
        "url": "https://example.org/spec",
        "accessed_at": "2026-12-31",
        "evidence_level": "DOCUMENTED",
        "notes": "Reviewed source."
    }
    item.update(overrides)
    return item


def capability(**overrides):
    item = {
        "name": "Example capability",
        "description": "Observable behavior.",
        "evidence_level": "HYPOTHESIS",
        "validation_method": "Define and run a repeatable test."
    }
    item.update(overrides)
    return item


def complete_draft(item):
    item["research_question"] = "What documented behavior does this target expose?"
    return item


def test_create_and_load_target(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    assert item["id"] == "sample-library"
    assert load_target("sample-library", tmp_path)["schema_version"] == "1.0"


@pytest.mark.parametrize("slug", ["a", "UPPER", "../escape", "two words", "x" * 64, "-bad", "bad_underscore"])
def test_invalid_target_ids_rejected(tmp_path, slug):
    with pytest.raises(RegistryError):
        new_target(slug, registry=tmp_path)


@pytest.mark.parametrize("slug", ["ab", "a1", "valid-target", "x" * 63])
def test_valid_target_ids_accepted(tmp_path, slug):
    assert new_target(slug, registry=tmp_path)["id"] == slug


def test_duplicate_target_is_rejected(tmp_path):
    new_target("sample-library", registry=tmp_path)
    with pytest.raises(RegistryError, match="already exists"):
        new_target("sample-library", registry=tmp_path)


def test_list_targets_is_sorted(tmp_path):
    new_target("zeta-target", registry=tmp_path)
    new_target("alpha-target", registry=tmp_path)
    assert [x["id"] for x in list_targets(tmp_path)] == ["alpha-target", "zeta-target"]


def test_missing_target_is_reported(tmp_path):
    with pytest.raises(RegistryError, match="not found"):
        load_target("missing-target", tmp_path)


def test_corrupt_json_is_not_silently_ignored(tmp_path):
    tmp_path.mkdir(exist_ok=True)
    (tmp_path / "broken.json").write_text("{not-json", encoding="utf-8")
    with pytest.raises(RegistryError, match="Cannot read"):
        list_targets(tmp_path)

def test_duplicate_json_keys_are_rejected(tmp_path):
    path = tmp_path / "duplicate.json"
    path.write_text('{"id":"first","id":"second"}', encoding="utf-8")
    with pytest.raises(RegistryError, match="Duplicate JSON object key"):
        load_target("duplicate", tmp_path)


def test_oversized_target_record_is_rejected(tmp_path):
    from org.registry import MAX_RECORD_BYTES
    path = tmp_path / "large.json"
    path.write_bytes(b" " * (MAX_RECORD_BYTES + 1))
    with pytest.raises(RegistryError, match="byte limit"):
        load_target("large", tmp_path)



def test_non_object_json_is_rejected(tmp_path):
    tmp_path.mkdir(exist_ok=True)
    (tmp_path / "array.json").write_text("[]", encoding="utf-8")
    with pytest.raises(RegistryError, match="JSON object"):
        load_target("array", tmp_path)


def test_new_record_is_created_as_incomplete_draft(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    assert any("research_question" in error for error in validate_target(item))
    item["research_question"] = "What documented behavior does this target expose?"
    assert validate_target(item) == []


def test_valid_source_and_capability_pass(tmp_path):
    item = complete_draft(new_target("sample-library", registry=tmp_path))
    item["sources"] = [source()]
    item["capabilities"] = [capability()]
    assert validate_target(item) == []


@pytest.mark.parametrize("url", [
    "javascript:alert(1)",
    "file:///etc/passwd",
    "//example.org/path",
    "https://user:pass@example.org/private",
    "https://example.org:bad/path",
    " https://example.org/",
    "https://example.org/path with spaces",
    "not a url",
    [],
    None,
])
def test_unsafe_or_invalid_source_urls_rejected(tmp_path, url):
    item = complete_draft(new_target("sample-library", registry=tmp_path))
    item["sources"] = [source(url=url)]
    assert any("URL must be an absolute HTTP(S)" in e for e in validate_target(item))


@pytest.mark.parametrize("date_value", ["31-12-2026", "2026-13-01", "yesterday", "", None, []])
def test_invalid_access_dates_rejected(tmp_path, date_value):
    item = complete_draft(new_target("sample-library", registry=tmp_path))
    item["sources"] = [source(accessed_at=date_value)]
    assert any("accessed_at must be an ISO 8601" in e for e in validate_target(item))


@pytest.mark.parametrize("level", ["GUESSED", "verified", [], {}, None, 1])
def test_invalid_source_evidence_levels_rejected(tmp_path, level):
    item = complete_draft(new_target("sample-library", registry=tmp_path))
    item["sources"] = [source(evidence_level=level)]
    assert any("invalid evidence_level" in e for e in validate_target(item))


@pytest.mark.parametrize("level", ["GUESSED", "verified", [], {}, None, 1])
def test_invalid_capability_evidence_levels_rejected(tmp_path, level):
    item = complete_draft(new_target("sample-library", registry=tmp_path))
    item["capabilities"] = [capability(evidence_level=level)]
    assert any("invalid evidence_level" in e for e in validate_target(item))


def test_non_object_source_is_reported(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    item["sources"] = ["not-an-object"]
    assert any("Source 0 must be an object" in e for e in validate_target(item))


def test_non_object_capability_is_reported(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    item["capabilities"] = [None]
    assert any("Capability 0 must be an object" in e for e in validate_target(item))


def test_capability_requires_all_fields(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    item["capabilities"] = [{"name": "Incomplete"}]
    errors = validate_target(item)
    assert any("Capability 0 is missing a non-empty 'description'" in e for e in errors)
    assert any("Capability 0 is missing a non-empty 'validation_method'" in e for e in errors)


def test_invalid_status_and_schema_are_reported(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    item["status"] = ["released"]
    item["schema_version"] = "99"
    errors = validate_target(item)
    assert any("Invalid target status" in e for e in errors)
    assert any("schema_version must be '1.0'" in e for e in errors)


def test_malformed_scope_is_reported(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    item["scope"] = {"in_scope": "not-a-list", "out_of_scope": [1]}
    errors = validate_target(item)
    assert any("scope.in_scope must be a list of strings" in e for e in errors)
    assert any("scope.out_of_scope must be a list of strings" in e for e in errors)


def test_invalid_top_level_types_do_not_crash_validator(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    item["status"] = []
    item["sources"] = [{"title": "x", "url": "https://example.org", "accessed_at": "2026-12-31", "evidence_level": []}]
    errors = validate_target(item)
    assert errors


def test_validator_rejects_non_object_record():
    assert validate_target([]) == ["Target record must be a JSON object."]


def test_registry_refuses_symlink_records(tmp_path):
    target = tmp_path / "real.json"
    target.write_text("{}", encoding="utf-8")
    link = tmp_path / "linked.json"
    try:
        link.symlink_to(target)
    except (OSError, NotImplementedError):
        pytest.skip("Symlink creation is unavailable for this runner.")
    with pytest.raises(RegistryError, match="symbolic link"):
        list_targets(tmp_path)


def test_atomic_creation_never_overwrites_existing_file(tmp_path):
    from org.registry import new_target

    new_target("sample-library", registry=tmp_path)
    original = (tmp_path / "sample-library.json").read_bytes()
    with pytest.raises(RegistryError, match="already exists"):
        new_target("sample-library", registry=tmp_path)
    assert (tmp_path / "sample-library.json").read_bytes() == original


def test_new_target_rejects_symlink_registry_directory(tmp_path):
    from org.registry import new_target

    real = tmp_path / "real"
    real.mkdir()
    linked = tmp_path / "linked"
    try:
        linked.symlink_to(real, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("Symlink creation is unavailable for this runner.")
    with pytest.raises(RegistryError, match="symbolic link"):
        new_target("sample-library", registry=linked)


def test_load_target_rejects_symlink_record(tmp_path):
    real = tmp_path / "real.json"
    real.write_text("{}", encoding="utf-8")
    linked = tmp_path / "sample-library.json"
    try:
        linked.symlink_to(real)
    except (OSError, NotImplementedError):
        pytest.skip("Symlink creation is unavailable for this runner.")
    with pytest.raises(RegistryError, match="symbolic link"):
        load_target("sample-library", tmp_path)
