from featureflag_lint.model import Flag, FlagConfig
from featureflag_lint.rules import RULES, check_config


def _cfg(flags):
    return FlagConfig(path="t.yaml", flags=flags)


def test_clean_config_is_silent():
    cfg = _cfg([Flag("new-ui", enabled=False, has_rollback=True,
                     has_permissions=True, owner="team-a")])
    assert check_config(cfg) == []


def test_ff001_stale():
    cfg = _cfg([Flag("old-flag", enabled=True, enabled_days=120,
                     has_rollback=True, has_permissions=True, owner="team-a")])
    assert any(i.rule == "FF001" for i in check_config(cfg))


def test_ff002_no_rollback():
    cfg = _cfg([Flag("new-flag", enabled=True, enabled_days=10,
                     has_rollback=False, has_permissions=True, owner="team-a")])
    assert any(i.rule == "FF002" for i in check_config(cfg))


def test_ff003_no_permissions():
    cfg = _cfg([Flag("new-flag", enabled=True, enabled_days=10,
                     has_rollback=True, has_permissions=False, owner="team-a")])
    assert any(i.rule == "FF003" for i in check_config(cfg))


def test_ff004_flag_explosion():
    cfg = _cfg([Flag(f"flag{i}", enabled=False, has_rollback=True,
                     has_permissions=True, owner="team-a") for i in range(101)])
    assert any(i.rule == "FF004" for i in check_config(cfg))


def test_ff005_no_owner():
    cfg = _cfg([Flag("new-flag", enabled=True, enabled_days=10,
                     has_rollback=True, has_permissions=True, owner="")])
    assert any(i.rule == "FF005" for i in check_config(cfg))


def test_rules_table_complete():
    ids = {r[0] for r in RULES}
    assert {"FF001", "FF002", "FF003", "FF004", "FF005"} == ids
