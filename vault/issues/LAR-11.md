---
type: issue
id: LAR-11
client: larkhall
severity: medium
kind: new-layout
route: close
status: verify
ask: tom
side_quest: never-seen-it-before
tags: [issue, larkhall, medium, verify]
layer: [ingestion]
---

# LAR-11 · Sales-invoice template changed from LCR-1238

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[larkhall]] | medium | new-layout | [[routes#Close]] | verify | [[tom]] |

Maya moved to a new PDF template from 15 Oct, with numbering continuing from LCR-1238.

**Agent should:** read both layouts. **Verify:** numbering gaps, VAT shown correctly on the new template (beans 0%, rental and consumables 20%), and no lines dropped.

**Side quest:** [[side-quests#Never seen it before]]
## Evidence
- `data/keane-keith-pack/clients/larkhall/email/2026-10-12_0930_maya_new_invoicing_app.eml`
- `data/keane-keith-pack/clients/larkhall/sales-invoices/`

## Rules
[[vat-food-and-hot-drinks]]

## Checklist
Closing #7 (see [[checklists]])
