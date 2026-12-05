---
type: issue
id: LAR-15
client: larkhall
severity: low
kind: reconciliation
route: close
status: verify
ask: maya
side_quest: none
tags: [issue, larkhall, low, verify]
layer: [reconciliation]
---

# LAR-15 · Market cash takings and Tuesday deposits

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[larkhall]] | low | reconciliation | [[routes#Close]] | verify | [[maya]] |

Card is about 70% (TillPoint, settled the next working day minus 1.75%); cash is about 30%, banked on Tuesdays. The till CSV covers card only. **Verify:** the cash deposits are reasonable against card takings, and the £300 float ([[LAR-03]]) isn't counted as takings.

## Evidence
- `data/keane-keith-pack/clients/larkhall/till/`
- `data/keane-keith-pack/clients/larkhall/bank/`

## Rules
[[vat-food-and-hot-drinks]]

## Checklist
Closing #5, VAT #6 (see [[checklists]])
