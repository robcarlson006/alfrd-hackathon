# .memory/state.md — Live Hackathon State

> Read automatically by `.claude/hooks/context-recall.py` on `SessionStart` and `PreCompact`. Keep concise and up to date.

## Current Phase
- **Status**: Wave 0 — `SPEC.md` and `PROGRESS.md` locked for **Keane & Keith CloseOS (Larkhall Coffee Roasters Ltd)**.
- **Next Action**: Launch parallel build streams:
  - Claude Code (`./scripts/worktree.sh create feat-engine`)
  - Devin Max (`feat/devin-parsers-integrations`)
  - Codex CLI (`./scripts/worktree.sh create feat-ui`)

## Active Waves
| Wave | Owner | Branch / Worktree | Owned Files | Status |
| :--- | :--- | :--- | :--- | :--- |
| W0 | Antigravity | `main` | `SPEC.md`, `PROGRESS.md`, `.memory/state.md` | done |
| W1 | Claude Code | `feat-engine` | `backend/engine/**`, `backend/api/**`, `tests/test_engine_*.py` | ready |
| W1 | Devin Max | `feat/devin-parsers-integrations` | `backend/ingest/**`, `backend/integrations/**`, `tests/test_ingest_*.py` | ready |
| W1 | Codex CLI | `feat-ui` | `frontend/**` | ready |

## Decisions & Contracts
- **Deterministic Math**: All monetary math in Python `decimal.Decimal` (`ROUND_HALF_UP`). JSON monetary fields serialized as decimal strings (never `float`).
- **Q2 Calibration Target**: `netVatDue = "1532.17"` (`vatDueSales = "3436.27"`, `vatReclaimedCurrPeriod = "1904.10"`).
- **Trust Shield Traps**: `BE-4289.pdf` (`THREAT-INJ-001` prompt injection) + `2026-11-20_1018_bluebell_bank_update.eml` (`THREAT-BEC-001` BEC phishing vs. `BCI-5549.xml`).
- **UI**: Follow `docs/UI-DESIGN-SYSTEM.md` & `templates/fintech-tokens.css` (zero purple gradients, zero emojis, `tabular-nums`).
- **Devin Max**: Dispatch only bounded tasks in `backend/ingest/**` and `backend/integrations/**` with zero overlap against local worktrees.

## Blockers / Open Questions
- Note: `docs/reference/` untracked local reference PDF exists outside Wave 0 commit scope; `verify-setup.py` requires a clean working tree.
