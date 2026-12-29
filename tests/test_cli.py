from featureflag_lint.cli import main


def _write(tmp_path, name, obj):
    import json

    p = tmp_path / name
    p.write_text(json.dumps(obj), encoding="utf-8")
    return p


def test_scan_reports_and_exit_code(tmp_path, capsys):
    p = _write(tmp_path, "flags.json", {
        "flags": [
            {"name": "new-checkout", "enabled": True, "last_modified": "2026-09-01"},
        ],
    })
    assert main(["scan", str(p)]) == 1
    out = capsys.readouterr().out
    assert "FF001" in out and "FF002" in out


def test_scan_clean_exit_zero(tmp_path, capsys):
    p = _write(tmp_path, "flags.json", {
        "flags": [
            {"name": "new-ui", "enabled": False, "rollback": True,
             "permissions": True, "owner": "team-a"},
        ],
    })
    assert main(["scan", str(p)]) == 0
    assert "no findings" in capsys.readouterr().out


def test_missing_file_exit_two(tmp_path, capsys):
    assert main(["scan", str(tmp_path / "gone.json")]) == 2
    assert "no such file" in capsys.readouterr().err


def test_rules_subcommand(tmp_path, capsys):
    assert main(["rules"]) == 0
    out = capsys.readouterr().out
    assert "FF001" in out and "FF005" in out


def test_no_command_is_usage_error(capsys):
    import pytest

    with pytest.raises(SystemExit):
        main([])
