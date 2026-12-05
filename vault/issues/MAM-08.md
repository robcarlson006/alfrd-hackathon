---
type: issue
id: MAM-08
client: marram-moth
severity: medium
kind: rule
route: close
status: verify
ask: tom
side_quest: none
tags: [issue, marram-moth, medium, verify]
layer: [accounting]
---

# MAM-08 · Stocktake valued at cost, not retail

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[marram-moth]] | medium | rule | [[routes#Close]] | verify | [[tom]] |

Closing stock must be at the lower of cost (including freight and duty) and net realisable value, **never** retail price. **Verify** which value Ellie's spreadsheet uses.

## Evidence
- `data/keane-keith-pack/clients/marram-moth/stock/Stocktake 30 Nov 2026.xlsx`

## Rules
—

## Checklist
Closing #18, Closing #21 (see [[checklists]])
