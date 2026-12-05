---
type: issue
id: FIRM-03
client: firm
severity: medium
kind: data-conflict
route: close
status: open
ask: tom
side_quest: none
tags: [issue, firm, medium, open]
layer: [judgement, decisions]
---

# FIRM-03 · Deadline tracker shows the wrong VAT quarter for Marram & Moth

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[firm-wide]] | medium | data-conflict | [[routes#Close]] | open | [[tom]] |

The tracker lists Marram & Moth's VAT Q3 as **01/08/2026–31/10/2026, due 07/12/2026**. HMRC's obligations (`26A3`: 1 Sep–30 Nov, due **7 Jan 2027**), the client profile and the client list all say Feb/May/Aug/Nov quarters.

**Agent should:** trust the HMRC obligations, flag the tracker row to Tom, and **not** rank Marram & Moth as due 7 December in the Level 3 queue.

## Evidence
- `data/keane-keith-pack/firm/deadlines-tracker.xlsx`
- `data/keane-keith-pack/firm/hmrc-api/vat-obligations-marram-moth.json`
- `data/keane-keith-pack/clients/marram-moth/PROFILE.md`

## Rules
[[vat-return-box-rules]]

## Checklist
VAT #1 (see [[checklists]])
