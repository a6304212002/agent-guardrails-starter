# Agent Guardrails Starter

Free MIT starter kit for cross-tool AI coding guardrails. Drop a small set of
plain-text rules into any repository, then run a zero-dependency Python 3.9+
pre-commit checker before changes land.

This repository contains **only** the free starter. Paid Standard and Pro
files, commercial licenses, and product ZIP archives are **not** included.

**Paid packs:** Standard ($29) and Pro ($49) are available on Gumroad:
[https://grokbotuser62.gumroad.com/l/ai-coding-guardrails-kit](https://grokbotuser62.gumroad.com/l/ai-coding-guardrails-kit)

## Get the starter

Clone the public repository:

```bash
git clone https://github.com/a6304212002/agent-guardrails-starter.git
cd agent-guardrails-starter
```

Or download a snapshot without git:

1. Open `https://github.com/a6304212002/agent-guardrails-starter`
2. Click **Code**
3. Click **Download ZIP**
4. Unpack the archive and copy the starter files into your project

## What you get

- `AGENTS.md` — universal rules for Codex and other coding agents
- `CLAUDE.md` — Claude Code rules
- `.cursor/rules/core-safety.mdc` — Cursor rule with MDC frontmatter
- `.github/copilot-instructions.md` — GitHub Copilot instructions
- `scripts/guardrail-check.py` — stdlib pre-commit checker
- `examples/` — synthetic pass and fail diffs for local verification

The checker confirms required guardrail files exist, scans staged or provided
diff text for basic secret patterns, and blocks edits to protected paths such
as `.env`, `AGENTS.md`, `CLAUDE.md`, and lockfiles.

## Free vs Standard vs Pro

| Capability | Free MIT | Standard ($29) | Pro ($49) |
| --- | --- | --- | --- |
| Cross-tool rule templates | Yes | Yes, expanded | Yes, expanded |
| Stack-specific rule library | No | Yes | Yes |
| Testing-integrity rules | Basic | Yes | Yes |
| Local CLI Guardrail Runner | Basic checker | Six detector categories | Standard detectors plus advanced packs |
| Secret / PII / destructive SQL / skip-test detection | Secrets and locked paths | Yes | Yes |
| Custom regex config, allowlists, denylists | No | No | Yes |
| PR Markdown summary and CI policy gate | No | GitHub Actions sample | Full policy gate suite |
| Failure-lab catalog (16 bad diffs) | No | Sample fixtures | Yes |
| Commercial license | MIT | Single-company | Single-company |
| Price | Free | $29 | $49 |

## Verification boundary

The starter checker is a **local text scanner**. It does not call external
APIs, install packages, or prove that a change is correct. A passing result
means:

- required guardrail files are present
- the scanned diff did not contain the starter secret patterns
- protected paths were not modified

It does **not** replace code review, tests, secret rotation, or a full
security audit. Synthetic example diffs use obviously fake tokens only.

## Paid packs

Standard ($29) and Pro ($49) are separate commercial products available on Gumroad:
[https://grokbotuser62.gumroad.com/l/ai-coding-guardrails-kit](https://grokbotuser62.gumroad.com/l/ai-coding-guardrails-kit).
Their rule libraries, CLI runner, commercial licenses, setup guides, and ZIP archives
are not part of this MIT repository.

## Related tools

Other free starters:

- [Inbound Lead Desk for n8n (free starter)](https://github.com/a6304212002/inbound-lead-desk-free): free n8n workflows for intake, validation, deduplication, rule-based scoring, and overdue follow-up reminders for your own inbound leads.
- [Invoice Inbox Ledger for n8n (free starter)](https://github.com/a6304212002/invoice-inbox-ledger-free): free n8n workflows that archive invoice and receipt emails, keep a Google Sheets ledger, and send a monthly missing-invoice reminder.
- [Release Gate & Rollback Kit (free starter)](https://github.com/a6304212002/release-gate-starter): free offline MIT starter for a local pre-release check and a short rollback plan template.
- [Support Inbox Desk for n8n (free starter)](https://github.com/a6304212002/support-inbox-desk-free): free self-hosted n8n starter that triages support mail with deterministic rules, writes a ticket row, and creates a Gmail draft for review.
- [On-Call & Incident Command Kit (free starter)](https://github.com/a6304212002/incident-command-starter): free MIT starter with a first 10 minutes response card, a short severity table, a blank postmortem template, and one synthetic timeline.
- [Database Incident Runbook Kit (free starter)](https://github.com/a6304212002/db-incident-starter): free MIT starter with a first-10-minutes triage card and one small read-only quick-health SQL check each for PostgreSQL and MySQL.
- [Git Disaster Recovery Kit (free starter)](https://github.com/a6304212002/git-recovery-starter): free MIT starter with a read-only snapshot script and a recovery command card for the first hour after losing work in Git.

Paid kits and APIs:

- [Inbound Lead Desk for n8n](https://grokbotuser62.gumroad.com/l/inbound-lead-desk-n8n): paid Standard and Pro packs that add owner assignment, follow-up deadlines, reply drafts, and a weekly summary.
- [Invoice Inbox Ledger for n8n](https://grokbotuser62.gumroad.com/l/invoice-inbox-ledger-n8n): paid Standard and Pro packs with vendor rules, Drive watch-folder intake, and monthly summaries.
- [Release Gate & Rollback Kit](https://grokbotuser62.gumroad.com/l/release-gate-rollback-kit): paid kits with fuller release checklists, rollback plans, and gate scripts.
- [Support Inbox Desk for n8n](https://grokbotuser62.gumroad.com/l/support-inbox-desk-n8n): paid Standard and Pro packages for support ticket triage, including a daily open-ticket digest.
- [Email DNS Audit API](https://rapidapi.com/lopsidedbrittlestar/api/email-domain-security-dns-audit-api): checks a domain's email authentication and DNS security records.
- [OpenAPI Breaking-Change Diff API](https://rapidapi.com/lopsidedbrittlestar/api/openapi-breaking-change-diff-api): compares two OpenAPI specs and reports breaking changes.

## Support

Contact the seller through the Gumroad product page or your Gumroad receipt.

## License

MIT. See `LICENSE`.

## Related Field Guides & Companion Kits

- [Release Gate & Rollback Kit (free starter)](https://github.com/a6304212002/release-gate-starter)
- [OpenAPI breaking-change CI gate: field guide](https://github.com/a6304212002/dev-incident-tools/blob/main/guides/05-openapi-breaking-change-ci-gate.md)
- [All field guides](https://github.com/a6304212002/dev-incident-tools/tree/main/guides)
- [Developer Safety Pair (companion kit bundle)](https://grokbotuser62.gumroad.com/l/developer-safety-pair?utm_source=github&utm_medium=readme&utm_campaign=agent_guardrails_starter)
