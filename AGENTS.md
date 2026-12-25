# AGENTS.md — Universal AI Coding Guardrails

These rules apply to Codex and any other coding agent working in this
repository. Follow them on every change.

## Scope and intent

- Change only what the task requires. Do not restyle unrelated files.
- Prefer the smallest correct diff. Do not rewrite working modules to match a
  personal style.
- If a requirement is ambiguous and the choice changes behavior, stop and ask.

## Secrets and credentials

- Never hardcode API keys, tokens, passwords, private keys, or connection
  strings.
- Never commit `.env`, `.env.*`, or credential JSON files.
- Read secrets from the environment or a local untracked file.
- If a secret appears in a diff, stop, remove it, and treat the value as
  compromised.

## Protected files

Do not edit these paths unless the user explicitly requests the change:

- `.env`, `.env.*`
- `AGENTS.md`, `CLAUDE.md`
- `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `poetry.lock`
- `.github/workflows/*`

Lockfile updates are allowed only when a dependency change requires them and
the user asked for that dependency change.

## Safety of generated code

- Do not disable TLS verification.
- Do not introduce `eval`, `exec`, or shell invocation with unsanitized input.
- Do not add destructive SQL (`DROP TABLE`, `DROP COLUMN`, `TRUNCATE`,
  `DELETE FROM` without `WHERE`) unless the user asked for a destructive
  migration and a rollback plan is included.
- Do not skip, xfail, or comment out tests to make CI pass.
- Do not add blanket lint suppressions (`eslint-disable`, `@ts-nocheck`,
  `@ts-ignore`, `# noqa`, `# type: ignore`) without a one-line justification
  next to a single statement.

## Data handling

- Do not put real customer emails, phone numbers, government IDs, or payment
  card numbers in source, fixtures, or logs.
- Use synthetic placeholders such as `user@example.com`.

## Verification

- Run the project's existing tests for the touched area.
- Run `python3 scripts/guardrail-check.py --staged` before proposing a commit
  when that script is present.
- Report failing tests honestly. Do not claim success without running them.
