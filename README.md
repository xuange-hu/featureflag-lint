# featureflag-lint

Audit **feature flag configs** for the operational issues that matter once
you have hundreds of flags: stale flags (enabled >90 days with no recent
activity), missing rollback strategies (no quick way to turn a flag off),
permission control gaps (anyone can toggle a production flag), and flag
explosion (too many flags for the team to manage).

Feature flag debt is technical debt with a blast radius. `featureflag-lint`
is the lint for it.

## Install

```bash
pip install featureflag-lint
```

## Quick start (中文)

```bash
# 审计一个 feature flag 配置（YAML/JSON）
featureflag-lint scan flags/production.yaml

# 列出规则
featureflag-lint rules
```

退出码：0 干净 · 1 有发现 · 2 解析错误。

## Usage (English)

```bash
# audit one flag config
featureflag-lint scan flags/production.yaml

# list the rule set
featureflag-lint rules
```

Exit codes: 0 clean · 1 findings · 2 parse error.

## Rules

| ID | Severity | What it catches |
|----|----------|-----------------|
| FF001 | high | Flag has been enabled >90 days with no recent activity (stale) |
| FF002 | high | Flag has no rollback strategy (no quick way to turn it off) |
| FF003 | medium | Flag has no permission control (anyone can toggle it) |
| FF004 | medium | Total flag count exceeds 100 (flag explosion) |
| FF005 | medium | Flag has no owner assigned |

## Example

```text
$ featureflag-lint scan flags/production.yaml
FF001  high     flag 'new-checkout' has been enabled 120 days with no recent activity
        fix: clean up the flag or document why it is still on
FF002  high     flag 'new-checkout' has no rollback strategy
        fix: add a kill switch or documented rollback procedure
2 findings (2 high)  max high
```

## Test

```bash
python -m pytest -q
```

## Known limits

- Audits the *config*, not the runtime: it cannot see actual flag usage.
- Staleness is based on the config's `last_modified` field; without it,
  the rule is skipped.
