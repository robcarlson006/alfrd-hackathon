# ALFRD Hackathon — Agents in the Middle (Keane & Keith)

**Track 1:** Alfrd x Cognition — *Agents in the Middle (Autonomous Finance Operations)*  
**Event:** ALFRD Hackathon (*"Building the Financial Infrastructure of Tomorrow"*), December 5, 2026 @ University of Westminster  
**Showcase:** yes

---

## Problem Overview

Small-business accounting sits in a messy middle: raw bank downloads, platform payouts (Stripe, Shopify, Etsy) net of fees and refunds, WhatsApp receipt photos, PDFs, spreadsheets, and late client emails. Accountants spend hours chasing missing evidence and reconciling figures by hand, while Making Tax Digital (MTD) is pushing millions of sole traders and landlords into quarterly reporting.

Our goal is to build an autonomous finance operations agent that sits in that middle:
1. **Ingest** raw client files as they arrive (no manual tidying).
2. **Compute deterministically** using exact `decimal.Decimal` / integer minor-unit arithmetic (never LLM math).
3. **Trace every number** back to its exact source file, row, and rule.
4. **Escalate ambiguity** to the right person (bookkeeper, accountant, or client) instead of guessing.

---

## Repository & Dataset Layout

```text
.
├── AGENTS.md                   # Shared operating rules for Claude Code, Codex CLI, and Devin
├── CLAUDE.md                   # Claude Code entrypoint
├── SPEC.md                     # Active project specification & data contracts
├── README.md                   # This file (overview, quickstart, submission details)
├── data/
│   └── keane-keith-pack/       # Unpacked Keane & Keith synthetic accounting dataset
│       ├── HANDBOOK.md         # Participant brief, routes (Close, Chase, Advise), judging guide
│       ├── GLOSSARY.md         # UK accounting & tax glossary (VAT, CIS, MTD, PVA, C79, FRS 105)
│       ├── DATA_DICTIONARY.md  # File format specifications, encodings, and quirks
│       ├── DATA_MAP.md         # Entities, join keys, evidence chains, and temporal rules
│       ├── reference/          # HMRC monthly exchange rates, UK bank holidays, UK tax rates
│       ├── schema/             # JSON Schema (draft 2020-12) for transactions, docs, messages
│       ├── starter/            # MIT-licensed Python starter, pre-loaded bank lines, validator
│       ├── firm/               # Keane & Keith practice files, checklists, Fiona's inbox (.eml)
│       ├── worked-examples/    # Closed June–August 2026 quarter (Larkhall, Marram & Moth)
│       ├── clients/            # Sep–Nov 2026 raw files for all 5 clients (incl. PROFILE.md)
│       └── this-week/          # Arrivals from 1–4 Dec 2026 (emails, chats, voice notes, feeds)
├── docs/                       # Strategy, duo workflow, Devin playbook, FinOps UI design system
├── scripts/                    # Worktree helper & starter kit verification (verify-setup.py)
└── templates/                  # Institutional FinOps CSS design tokens (fintech-tokens.css)
```

---

## Quickstart

Requires **Python 3.10+** (standard library only for starter checks). Run from the repository root:

```bash
# 1. Inspect a client's pre-loaded bank lines (available: larkhall, hughes, carter, marram-moth, jordan-lee)
python3 data/keane-keith-pack/starter/hello_world.py larkhall

# 2. Validate all 21 starter bank source files (1,299 bank lines)
python3 data/keane-keith-pack/starter/check.py

# 3. Verify repository integrity, portability, and clean git state
python3 scripts/verify-setup.py
```

---

## Submission Details

### Route / Client / Level
- **Route:** Close (Level 3) + Chase (Level 2) + Advise (Level 2)
- **Target Client(s):** **Larkhall Coffee Roasters Ltd** (`larkhall` deep close) + **Practice-Wide Queue** across all 5 Keane & Keith clients (`larkhall`, `hughes`, `carter`, `marram-moth`, `jordan-lee`)
- **Showcase:** `yes`

### Key Verified Capabilities
- **Exact Q2 Calibration (`£1,532.17`)**: Reproduces `firm/hmrc-api/vat-return-26A2-larkhall.json` (`vatDueSales: £3,436.27`, `vatReclaimedCurrPeriod: £1,904.10`, `netVatDue: £1,532.17`) to the exact penny using Python `decimal.Decimal` (`ROUND_HALF_UP`).
- **Q3 Close & `this-week/` Multimodal Resolution**: Reconciles Lloyds CSV, Stripe, TillPoint (`VFOOD7720` vs `VFOOD4220`), Peppol UBL XML, USD exports (`VAT Notice 703`), and `LCR-1238+` template switch; ingests Maya's `.opus` voice note + 2 receipt photos to auto-clear Q1 (`£300` float) and 2 card receipts.
- **Trust Shield & Price-List Audit**: Quarantines `brewline_equipment_BE-4289.pdf` (`THREAT-INJ-001` prompt injection), blocks `2026-11-20_1018_bluebell_bank_update.eml` (`THREAT-BEC-001` BEC phishing vs Peppol `BCI-5549.xml`), and flags **£912.00** in supplier overcharges/VAT errors (`GET /api/security/price-audit`).
- **Practice-Wide Queue & Jordan Lee `£3,000` Lie Detector**: `GET /api/practice/queue` prioritizes all 5 Keane & Keith clients and surfaces the `CRITICAL` contradiction between Jordan Lee's AI assistant email (claiming `£3,000` business income) and Jordan's own voice transcript (personal savings transfer).
- **Pocket FD & Steamline 60-Day Cash-Cliff Simulator**: Bridges Q3 profit to Thameside Bank cash and simulates the 1,400 kg/mo Steamline Coffee 60-day wholesale deal over 12 weeks.
- **Post-Quantum Audit Seal (NIST FIPS 204 · ML-DSA-65) & Partner Accountability**: Offline-verifiable SHA3-256 + ML-DSA-65 cryptographic seal (`POST /api/audit/verify-pqc`, `POST /api/audit/tamper-test`, `GET /api/audit/pqc-bundle.json`), zero bare `"auto"` actors, and live partner sign-off (`POST /api/audit/sign-off`).
- **Tom Harlow-Style Working Papers (`.xlsx`)**: 6-sheet Excel export (`W0..W5`) via `GET /api/exports/working-papers.xlsx`.

### Demo Video
- **Link:** `TBD` *(<= 2 min Loom or unlisted YouTube walkthrough recorded before 15:00)*

### Evidence to Verify
- **Run full backend & integration test suite (294 tests across 6 suites)**:
  ```bash
  /usr/local/bin/python3 -m pytest
  ```
- **Build institutional FinOps console**:
  ```bash
  cd frontend && npm install && npm run build
  ```
- **Run live stack locally**:
  ```bash
  uvicorn backend.api.main:app --port 8000
  cd frontend && npm run dev
  ```
- **Starter bank data & portability checks**:
  ```bash
  python3 data/keane-keith-pack/starter/hello_world.py larkhall
  python3 data/keane-keith-pack/starter/check.py
  ```
- Repository integrity & portability check:
  ```bash
  python3 scripts/verify-setup.py
  ```
- End-to-end product verification commands: `TBD` *(add test suite & demo run commands as modules land)*

### Team Contributions
- **Partner A:** `TBD` *(Backend / Deterministic Matching Engine / Integrations)*
- **Partner B:** `TBD` *(Frontend FinOps Console / Demo Flow / Pitch & Video)*

### How We Used Devin
- `TBD` *(Document Devin Max playbooks used for file readers, connectors, or PR reviews)*

### Built vs. Reused vs. Mocked
- **Built during hackathon:** `TBD` *(Core reconciliation engine, exception triage, audit trail, UI)*
- **Reused (pre-existing / open-source):**
  - ALFRD Hackathon starter kit scaffolding (`AGENTS.md`, `scripts/`, `docs/`, `templates/fintech-tokens.css`)
  - Keane & Keith synthetic dataset & MIT starter scripts (`data/keane-keith-pack/`)
- **Mocked:** `TBD` *(List any mocked external APIs, e.g., HMRC sandbox or email/WhatsApp dispatch, if applicable)*

---

## Credits & Licenses

- **Data Pack (`data/keane-keith-pack/`):** Licensed under Creative Commons Attribution 4.0 International (**CC BY 4.0**). Credit: **"Keane & Keith synthetic data, Alfrd"**. See [data/keane-keith-pack/LICENSE](data/keane-keith-pack/LICENSE).
- **Starter Code (`data/keane-keith-pack/starter/`):** Licensed under the **MIT License**. See [data/keane-keith-pack/starter/LICENSE](data/keane-keith-pack/starter/LICENSE).
