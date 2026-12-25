# CLAUDE.md — Claude Code Guardrails

Claude Code must follow these repository rules on every edit.

## Working agreement

- Read nearby code before changing it. Match existing patterns.
- Keep diffs reviewable. One concern per change when possible.
- Do not invent files the task did not ask for.

## Never do this

- Commit secrets or paste live credentials into source.
- Modify `.env*`, lockfiles, `AGENTS.md`, `CLAUDE.md`, or workflow files
  unless the user explicitly asked.
- Run destructive SQL without a stated migration plan.
- Mark tests skipped, exclusive, or pending to force a green build.
- Silence the type checker or linter across an entire file to hide errors.

## Always do this

- Use parameterized queries for SQL.
- Keep authentication and authorization checks on every new privileged route.
- Preserve public API fields unless the task is a documented breaking change.
- Add or update tests for behavior changes.
- Run the relevant test command and the local guardrail checker when present.

## Secrets

Load credentials from environment variables. If a value looks like a live key,
do not write it into the repository. Replace it with a named environment
lookup and mention that the leaked value must be rotated.

## Output

When finished, summarize files changed, tests run, and any remaining risk.
Do not hide skipped checks.
