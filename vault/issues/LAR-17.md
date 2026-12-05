---
type: issue
id: LAR-17
client: larkhall
severity: medium
kind: purchases
route: close
status: verify
ask: tom
side_quest: none
tags: [issue, larkhall, medium, verify]
layer: [reconciliation, accounting]
---

# LAR-17 · Duplicate bills, price-list overcharges, Bluebell PDF vs XML

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[larkhall]] | medium | purchases | [[routes#Close]] | verify | [[tom]] |

Bills that may have arrived twice (e.g. the Northfold label bill photographed on WhatsApp on 9 Oct and also emailed as NF-8841). Bluebell and Pressmark have agreed H2 price lists. Bluebell sends both a PDF and a UBL XML e-invoice.

**Verify:** whether any duplicate, overcharge or PDF/XML mismatch is actually there. Green coffee should carry 0% VAT.

## Evidence
- `data/keane-keith-pack/clients/larkhall/bills/`
- `data/keane-keith-pack/clients/larkhall/price-lists/`

## Rules
[[vat-input-tax-evidence]]

## Checklist
Closing #13, Closing #14, VAT #13, VAT #19 (see [[checklists]])
