# Example diffs

These unified diffs are synthetic. Tokens are fake and exist only to exercise
`scripts/guardrail-check.py`.

| File | Expected checker result |
| --- | --- |
| `pass.diff` | exit 0 with `--skip-setup` |
| `fail-secret.diff` | exit 1, secret pattern |
| `fail-locked-file.diff` | exit 1, locked path `AGENTS.md` |

```bash
python3 scripts/guardrail-check.py --diff-file examples/pass.diff --skip-setup
python3 scripts/guardrail-check.py --diff-file examples/fail-secret.diff --skip-setup
python3 scripts/guardrail-check.py --diff-file examples/fail-locked-file.diff --skip-setup
```
