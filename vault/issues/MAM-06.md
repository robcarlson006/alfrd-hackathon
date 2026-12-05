---
type: issue
id: MAM-06
client: marram-moth
severity: medium
kind: rule
route: close
status: core
ask: none
side_quest: none
tags: [issue, marram-moth, medium, core]
layer: [accounting]
---

# MAM-06 · Etsy fees: reverse-charge VAT invoices, fee changes, Monday deposits

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[marram-moth]] | medium | rule | [[routes#Close]] | core | — |

Etsy Ireland UC sends monthly **reverse-charge** VAT invoices for its fees, so they go in **Box 1 and Box 4**. The UK regulatory fee went up to 0.48% in June, there are 6.5% transaction fees and Offsite Ads, and the Monday deposit moves to Tuesday after a bank holiday. Gross up each deposit.

## Evidence
- `data/keane-keith-pack/clients/marram-moth/etsy/`

## Rules
[[reverse-charge-overseas-services]] · [[platform-payout-gross-up]]

## Checklist
VAT #9, VAT #10, Closing #8 (see [[checklists]])
