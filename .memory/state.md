# .memory/state.md — Live Hackathon State

> Read automatically by `.claude/hooks/context-recall.py` on `SessionStart` and `PreCompact`. Keep concise and up to date.

## Current Phase
- **Status**: Starter kit initialized (pre-hackathon, zero product code).
- **Next Action**: Run `/kickoff` at hackathon start to lock Track, `SPEC.md`, and Duo Ownership.

## Active Waves
| Wave | Owner | Branch / Worktree | Owned Files | Status |
| :--- | :--- | :--- | :--- | :--- |
| W0 | Setup | `main` | Starter kit configs & docs | ready |

## Decisions & Contracts
- **Deterministic Math**: All monetary math in `decimal.Decimal` or integer minor units.
- **UI**: Follow `docs/UI-DESIGN-SYSTEM.md` & `templates/fintech-tokens.css`.
- **Devin Max**: Dispatch only bounded tasks from `.devin/playbooks/` with zero overlap against local worktrees.

## Blockers / Open Questions
- None.
