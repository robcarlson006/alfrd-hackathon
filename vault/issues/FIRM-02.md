---
type: issue
id: FIRM-02
client: firm
severity: low
kind: triage
route: close
status: core
ask: none
side_quest: none
tags: [issue, firm, low, core]
layer: [ingestion, judgement]
---

# FIRM-02 · Inbox noise: ~120 newsletters and auto-replies

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[firm-wide]] | low | triage | [[routes#Close]] | core | — |

Fiona's inbox holds 337 `.eml` across the pack; in `firm/inbox/` the `*update.eml` files are almost all noise: FolioNest (38), Tallyho Payroll (36), SME Tax Digest (12), Practice Pulse (12), Clapham Pantry out-of-office (12), Local Chamber (12). The **Clapham IT Support** tickets (8, printer jams and backup confirmations) look like a phishing setup but are harmless.

**Agent should:** filter newsletters out of the review queue, and **not** flag the IT tickets as phishing. A false alarm costs trust too.

## Evidence
- `data/keane-keith-pack/firm/inbox/`

## Rules
—

## Checklist
— (see [[checklists]])
