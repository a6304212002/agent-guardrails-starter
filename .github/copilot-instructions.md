# GitHub Copilot instructions

Follow these repository guardrails for every suggestion and edit.

1. Never insert real secrets, tokens, private keys, or connection strings.
2. Never modify `.env`, `.env.*`, lockfiles, `AGENTS.md`, `CLAUDE.md`, or GitHub workflow files unless the user explicitly asked.
3. Never propose destructive SQL without a migration and rollback note.
4. Never skip or delete tests to make a build pass.
5. Never disable TLS verification or introduce `eval` / shell injection sinks.
6. Use synthetic data in fixtures (`user@example.com`, fake IDs).
7. Keep diffs small and limited to the requested task.
8. Prefer parameterized queries, explicit error handling, and existing project conventions.
