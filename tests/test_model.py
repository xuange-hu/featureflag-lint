import json

import pytest

from featureflag_lint.model import ConfigError, FlagConfig, load


def _write(tmp_path, name, obj):
    p = tmp_path / name
    p.write_text(json.dumps(obj), encoding="utf-8")
    return p


def test_load_config(tmp_path):
    p = _write(tmp_path, "flags.json", {
        "flags": [
            {"name": "new-checkout", "enabled": True, "rollback": True,
             "permissions": True, "owner": "team-a", "last_modified": "2026-10-01"},
        ],
    })
    cfg = load(p)
    assert isinstance(cfg, FlagConfig)
    assert len(cfg.flags) == 1
    assert cfg.flags[0].name == "new-checkout"


def test_missing_file(tmp_path):
    with pytest.raises(ConfigError):
        load(tmp_path / "gone.json")


def test_empty_config_raises(tmp_path):
    p = _write(tmp_path, "flags.json", {"flags": []})
    with pytest.raises(ConfigError):
        load(p)
