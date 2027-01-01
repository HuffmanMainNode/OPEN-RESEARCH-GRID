from org.cli import main


def invoke(args, capsys):
    code = main(args)
    return code, capsys.readouterr()


def test_cli_create_list_inspect_validate_export(tmp_path, capsys):
    root = str(tmp_path / "registry")
    code, out = invoke(["--registry", root, "target", "new", "demo-target", "--title", "Demo Target"], capsys)
    assert code == 0
    assert "Created target: demo-target" in out.out

    code, out = invoke(["--registry", root, "target", "list"], capsys)
    assert code == 0
    assert "demo-target" in out.out

    code, out = invoke(["--registry", root, "target", "inspect", "demo-target"], capsys)
    assert code == 0
    assert '"id": "demo-target"' in out.out

    record_path = tmp_path / "registry" / "demo-target.json"
    record = __import__("json").loads(record_path.read_text(encoding="utf-8"))
    record["research_question"] = "What is the documented behavior of this example target?"
    record_path.write_text(__import__("json").dumps(record), encoding="utf-8")
    code, out = invoke(["--registry", root, "target", "validate", "demo-target"], capsys)
    assert code == 0
    assert "Validation passed" in out.out

    export_path = tmp_path / "exports" / "demo.json"
    code, out = invoke(["--registry", root, "target", "export", "demo-target", "--output", str(export_path)], capsys)
    assert code == 0
    assert '"id": "demo-target"' in export_path.read_text(encoding="utf-8")


def test_cli_invalid_target_returns_error(tmp_path, capsys):
    code, out = invoke(["--registry", str(tmp_path), "target", "new", "../escape"], capsys)
    assert code == 2
    assert "Target ID" in out.err


def test_cli_missing_target_returns_error(tmp_path, capsys):
    code, out = invoke(["--registry", str(tmp_path), "target", "inspect", "missing-target"], capsys)
    assert code == 2
    assert "Target not found" in out.err


def test_cli_list_empty_registry(tmp_path, capsys):
    code, out = invoke(["--registry", str(tmp_path), "target", "list"], capsys)
    assert code == 0
    assert "No targets found" in out.out


def test_cli_validate_reports_invalid_dossier(tmp_path, capsys):
    root = tmp_path / "targets"
    root.mkdir()
    (root / "bad-target.json").write_text('{"id":"bad-target","status":"impossible"}', encoding="utf-8")
    code, out = invoke(["--registry", str(root), "target", "validate", "bad-target"], capsys)
    assert code == 1
    assert "Validation failed" in out.out
