import pytest
from org.registry import RegistryError, list_targets, load_target, new_target, validate_target

def test_create_and_load(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    assert item["id"] == "sample-library"
    assert load_target("sample-library", tmp_path)["schema_version"] == "1.0"

def test_duplicate_rejected(tmp_path):
    new_target("sample-library", registry=tmp_path)
    with pytest.raises(RegistryError):
        new_target("sample-library", registry=tmp_path)

def test_path_traversal_rejected(tmp_path):
    with pytest.raises(RegistryError):
        new_target("../outside", registry=tmp_path)

def test_list_sorted(tmp_path):
    new_target("zeta-target", registry=tmp_path)
    new_target("alpha-target", registry=tmp_path)
    assert [x["id"] for x in list_targets(tmp_path)] == ["alpha-target", "zeta-target"]

def test_new_record_validates(tmp_path):
    assert validate_target(new_target("sample-library", registry=tmp_path)) == []

def test_invalid_evidence_level_rejected(tmp_path):
    item = new_target("sample-library", registry=tmp_path)
    item["sources"] = [{"title":"Example","url":"https://example.org","accessed_at":"2026-12-31","evidence_level":"GUESSED"}]
    assert any("invalid evidence_level" in e for e in validate_target(item))
