# Quickstart

Use this starter in any existing repository. No package install is required.

## 1. Copy the guardrail files

From the unpacked starter directory, copy these paths into the target repo
root:

```bash
cp AGENTS.md /path/to/your-repo/AGENTS.md
cp CLAUDE.md /path/to/your-repo/CLAUDE.md
mkdir -p /path/to/your-repo/.cursor/rules /path/to/your-repo/.github /path/to/your-repo/scripts
cp .cursor/rules/core-safety.mdc /path/to/your-repo/.cursor/rules/core-safety.mdc
cp .github/copilot-instructions.md /path/to/your-repo/.github/copilot-instructions.md
cp scripts/guardrail-check.py /path/to/your-repo/scripts/guardrail-check.py
```

Keep the filenames unchanged. Coding agents and the checker look for these
exact paths.

## 2. Run the checker locally

```bash
cd /path/to/your-repo
python3 scripts/guardrail-check.py --staged
```

To scan a saved diff instead of the git index:

```bash
python3 scripts/guardrail-check.py --diff-file examples/pass.diff --skip-setup
```

Exit codes:

- `0` — pass
- `1` — blocking finding or missing required file
- `2` — CLI or git error

## 3. Try the synthetic examples

From the starter repository:

```bash
python3 scripts/guardrail-check.py --diff-file examples/pass.diff --skip-setup
python3 scripts/guardrail-check.py --diff-file examples/fail-secret.diff --skip-setup
python3 scripts/guardrail-check.py --diff-file examples/fail-locked-file.diff --skip-setup
```

The pass diff should exit `0`. The fail diffs should exit `1`.

## 4. Optional: run on every commit

Create `.git/hooks/pre-commit`:

```bash
#!/usr/bin/env bash
set -euo pipefail
python3 scripts/guardrail-check.py --staged
```

Then:

```bash
chmod +x .git/hooks/pre-commit
```

## 5. Tell the agent to follow the rules

Open the project in your coding tool. Cursor reads `.cursor/rules/`, Claude
Code reads `CLAUDE.md`, Copilot reads `.github/copilot-instructions.md`, and
Codex-style agents read `AGENTS.md`. Keep those files in the repo so every
session starts from the same constraints.

## Notes

- The checker uses Python 3.9+ and the standard library only.
- Example secrets in `examples/` are fake and exist only to prove detection.
- This free starter does not include the Standard or Pro CLI, commercial
  license, or paid rule packs.
