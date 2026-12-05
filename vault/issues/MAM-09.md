---
type: issue
id: MAM-09
client: marram-moth
severity: low
kind: rule
route: close
status: core
ask: none
side_quest: none
tags: [issue, marram-moth, low, core]
layer: [accounting]
---

# MAM-09 · Black Friday sales paid out after 30 Nov

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[marram-moth]] | low | rule | [[routes#Close]] | core | — |

Code BF2026 (27 Nov). Sales belong in this quarter even if paid out in December (invoice basis). Reconcile the amount still with the platforms at 30 Nov.

## Evidence
- `data/keane-keith-pack/clients/marram-moth/shopify/`
- `data/keane-keith-pack/clients/marram-moth/etsy/`

## Rules
[[platform-payout-gross-up]]

## Checklist
Closing #9 (see [[checklists]])
