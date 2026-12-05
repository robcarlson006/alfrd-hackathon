# PROGRESS.md — Keane & Keith CloseOS Build Ledger

> Judge-visible engineering ledger tracking parallel quad-agent execution, dataset discoveries, deterministic verification gates, and git commits.

## Wave Tracker

| Wave | Window (UTC) | Scope | Owner(s) | Status |
| :--- | :--- | :--- | :--- | :--- |
| **W0** | 11:30–11:38 | Starter kit compliance, dataset pack, contract lock (`SPEC.md`), progress ledger | Antigravity (Coordinator) | `DONE` (`75b6695`) |
| **W1** | 11:38–12:05 | Deterministic Close Engine + Q2 Calibration (`£1,532.17`) + Trust Shield + Parsers + UI Shell | Claude Code, Devin Max, Codex CLI | `DONE` (`e889125`, `75860ed`, `3b2b49d`) |
| **W2** | 11:55–12:10 | Working-papers `.xlsx` export, supplier price-list audit, offline FIPS 204 ML-DSA-65 PQC audit seal | Devin Max | `DONE` (`f5871d2`, `7c1ae41`) |
| **W3** | 12:10–12:16 | Serial merge onto `main`, wire live FastAPI endpoints (`price-audit`, `.xlsx`, `pqc`), `pypdf 6.x` compatibility | Antigravity (`coder`) | `DONE` |
| **W4** | 12:16–12:25 | Audit Trail partner accountability upgrade + live ML-DSA-65 PQC UI card (`2431fd9`) | Antigravity (`coder`) | `DONE` |
| **W5** | 12:25–12:33 | Practice-Wide Queue (`5` clients) + Jordan Lee `£3,000` Lie Detector + Zero-Float API Contract Tests + Final Polish | All 4 Agents | `DONE` |

## Quad-Agent Ownership Matrix

| Agent | Branch / Worktree | Owned Paths | Verification Gate |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `main` | `SPEC.md`, `PROGRESS.md`, `.memory/state.md`, `README.md`, integration | `python3 scripts/verify-setup.py` |
| **Claude Code** | `feat-engine` -> `main` | `backend/engine/**`, `backend/api/**`, `tests/test_engine_*.py` | `pytest tests/test_engine_larkhall.py` |
| **Devin Max** | `feat/devin-*` -> `main` | `backend/ingest/**`, `backend/integrations/**`, `backend/security/**`, `tests/test_ingest_*.py`, `tests/test_working_papers_audit.py`, `tests/test_pqc_mldsa.py` | `pytest` (all 3 suites) |
| **Codex CLI** | `feat/feat-ui` -> `main` | `frontend/**` | `cd frontend && npm run build` |

## Milestones & Verified Targets
- **Q2 Calibration Exact Penny Match**: `worked-examples/larkhall/` matches `firm/hmrc-api/vat-return-26A2-larkhall.json` (`netVatDue = "1532.17"`, `vatDueSales = "3436.27"`, `vatReclaimedCurrPeriod = "1904.10"`).
- **Q3 Close & `this-week/` Multimodal Resolution**: Closes Sep–Nov 2026 across Lloyds CSV, Stripe, TillPoint (`VFOOD7720` vs `VFOOD4220`), Peppol BIS 3.0 XML, USD exports (`VAT Notice 703`), and `LCR-1238+` template switch; ingests Maya's `.opus` note + 2 receipt photos to clear Q1 (`£300` float) + 2 card receipts.
- **Trust Shield**: Quarantines `brewline_equipment_BE-4289.pdf` (`THREAT-INJ-001` prompt injection), blocks `2026-11-20_1018_bluebell_bank_update.eml` (`THREAT-BEC-001` BEC phishing vs `BCI-5549.xml`), and flags Pressmark/Bluebell price-list variances via `GET /api/security/price-audit`.
- **Post-Quantum Audit Seal (FIPS 204 ML-DSA-65)**: Live SHA3-256 hash chain + ML-DSA-65 signature over the audit log & Q3 VAT return (`GET /api/audit/pqc-bundle.json`, `POST /api/audit/verify-pqc`, `POST /api/audit/tamper-test`).
- **Working Papers Export**: Tom Harlow-style 6-sheet Excel workbook (`W0..W5`) streamed via `GET /api/exports/working-papers.xlsx`.

## Live Reviewer Feedback Incorporated
- **Explicit Partner Accountability (Zero Bare `"auto"`)**: Replaced bare `"auto"` actor labels with `actor_type` (`deterministic_rule` | `ai_triage` | `human`), readable `actor_label` (`CloseOS Rule Engine`, `CloseOS Trust Shield`, `CloseOS Multimodal Triage`), and explicit `accountable_owner` (`Fiona Keane, ACA (Engagement Partner)` / `Tom Harlow, AAT (Senior Bookkeeper)`).
- **Live Partner Sign-Off & PQC Re-Seal (`POST /api/audit/sign-off`)**: Added one-click **"Sign Off as Fiona Keane, ACA"** in Audit Trail that flips pending automated entries to `Signed Off`, appends an immutable human sign-off event, and re-seals + verifies the FIPS 204 ML-DSA-65 ledger.
- **Interactive Post-Quantum Audit Seal Card**: Added **Post-Quantum Audit Seal (NIST FIPS 204 · ML-DSA-65)** panel in Audit Trail wired to live `Verify PQC Seal`, `Run 1p Tamper Test` (`InvalidSignature` proof), and `Download Bundle (.json)`.

## Verification Checklist
- [x] Starter kit locked to ALFRD Track (`31edde8`)
- [x] Keane & Keith dataset pack committed (`3b706cf`)
- [x] `SPEC.md` contracts & endpoints locked (`75b6695`)
- [x] All 6 `pytest` suites passing: **294 passed, 0 failed** (`tests/test_engine_larkhall.py`, `tests/test_ingest_larkhall.py`, `tests/test_working_papers_audit.py`, `tests/test_pqc_mldsa.py`, `tests/test_practice_triage.py`, `tests/test_api_contracts.py`)
- [x] Frontend `cd frontend && npm run build` exits 0 (`tsc --noEmit && vite build`)
- [x] `GET /api/practice/queue` live across all 5 Keane & Keith clients + Jordan Lee `£3,000` Lie Detector
- [x] `verify-setup.py` portability & secret scan clean (only untracked `docs/reference/` local PDF outside repo scope)

## Commit Log
- `31edde8` — `chore: lock starter kit to ALFRD Track (Agents in the Middle)`
- `faafd37` — `fix: prune venv/node_modules in verify-setup portability scan`
- `3b706cf` — `Add Keane & Keith dataset pack and judge-ready README`
- `75b6695` — `fix(spec): remove example home-path literal for portability check`
- `e889125` — `feat(engine): deterministic Larkhall Q2/Q3 close, Trust Shield, Pocket FD, FastAPI`
- `75860ed` — `Merge remote-tracking branch 'origin/feat/devin-parsers-integrations'`
- `f5871d2` — `Merge remote-tracking branch 'origin/feat/devin-working-papers-audit'`
- `7c1ae41` — `Merge remote-tracking branch 'origin/feat/devin-pqc-mldsa'`
- `3b2b49d` — `Merge branch 'feat/feat-ui'`
