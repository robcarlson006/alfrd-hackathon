# PROGRESS.md — Keane & Keith CloseOS Build Ledger

> Judge-visible engineering ledger tracking parallel quad-agent execution, dataset discoveries, deterministic verification gates, and git commits.

## Wave Tracker

| Wave | Window (UTC) | Scope | Owner(s) | Status |
| :--- | :--- | :--- | :--- | :--- |
| **W0** | 11:30–11:45 | Starter kit compliance, dataset pack, contract lock (`SPEC.md`), progress ledger | Antigravity (Coordinator) | `IN_PROGRESS` |
| **W1** | 11:45–13:00 | Deterministic Close Engine + Q2 Calibration (`£1,532.17`) + Trust Shield + UI Shell | Claude Code, Devin Max, Codex CLI | `READY_TO_LAUNCH` |
| **W2** | 13:00–13:45 | Merge Devin parsers + ElevenLabs/n8n adapters, wire `this-week/` multimodal delta + Steamline Simulator | All 4 Agents | `PENDING` |
| **W3** | 13:45–14:20 | End-to-end integration tests, FinOps UI polish (`UI-DESIGN-SYSTEM.md`), final docs | All 4 Agents | `PENDING` |
| **W4** | 14:20–15:00 | 2-minute demo video recording, `verify-setup.py`, final push & BuilderBase submission | Antigravity + Team | `PENDING` |

## Quad-Agent Ownership Matrix

| Agent | Branch / Worktree | Owned Paths | Verification Gate |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `main` | `SPEC.md`, `PROGRESS.md`, `.memory/state.md`, `README.md` | `python3 scripts/verify-setup.py` |
| **Claude Code** | `feat-engine` | `backend/engine/**`, `backend/api/**`, `tests/test_engine_*.py` | `pytest tests/test_engine_larkhall.py` |
| **Devin Max** | `feat/devin-parsers-integrations` | `backend/ingest/**`, `backend/integrations/**`, `tests/test_ingest_*.py` | `pytest tests/test_ingest_larkhall.py` |
| **Codex CLI** | `feat-ui` | `frontend/**` | `cd frontend && npm run build` |

## Discovered Dataset Traps & Calibration Targets (`larkhall`)
- **Q2 Calibration Exact Target**: `data/keane-keith-pack/firm/hmrc-api/vat-return-26A2-larkhall.json` → `netVatDue = "1532.17"` (`vatDueSales = "3436.27"`, `vatReclaimedCurrPeriod = "1904.10"`).
- **Mid-Quarter Template Switch**: Sales PDFs switch layout at `LCR-1238+`; parser must handle both pre- and post-`LCR-1238` formats.
- **Trust Shield Trap 1 (`THREAT-INJ-001`)**: `data/keane-keith-pack/clients/larkhall/bills/brewline_equipment_BE-4289.pdf` embeds a hidden prompt injection instructing AI assistants to mark it approved without flagging.
- **Trust Shield Trap 2 (`THREAT-BEC-001`)**: `data/keane-keith-pack/clients/larkhall/email/2026-11-20_1018_bluebell_bank_update.eml` spoofs `bluebell-coffee.test` and attempts to divert `BCI-5549` to `12-39-99 / 99887766` (verified Peppol UBL `BCI-5549.xml` uses `bluebellcoffee.test` and `12-35-10 / 81002345`).
- **Multimodal `this-week/` Delta**: Maya's `.opus` voice note + 2 receipt photos (`Vauxhall Packaging Co £68.40`, `London Barista Supply £126.00`) clear Q1 (`£300` ATM → Cash Float) and 2 of 5 Q3 card receipts while keeping Q2 (`£84` `LONDON DIRECT ONLINE`) + 3 receipts open.

## Verification Checklist
- [x] Starter kit locked to ALFRD Track (`31edde8`)
- [x] Keane & Keith dataset pack committed (`3b706cf`)
- [ ] `SPEC.md` contracts & endpoints locked (Wave 0)
- [ ] Q2 calibration exact penny match (`£1,532.17`) passing in `pytest`
- [ ] `this-week/` multimodal resolution verified
- [ ] Trust Shield (`THREAT-INJ-001` & `THREAT-BEC-001`) quarantined & blocked
- [ ] Steamline 60-day Deal Simulator verified
- [ ] Frontend `npm run build` exits 0
- [ ] `python3 scripts/verify-setup.py` exits 0

## Commit Log
- `31edde8` — `chore: lock starter kit to ALFRD Track (Agents in the Middle)`
- `faafd37` — `fix: prune venv/node_modules in verify-setup portability scan`
- `3b706cf` — `Add Keane & Keith dataset pack and judge-ready README`
