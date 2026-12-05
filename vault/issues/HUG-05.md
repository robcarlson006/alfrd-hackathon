---
type: issue
id: HUG-05
client: hughes
severity: high
kind: rule
route: close
status: core
ask: none
side_quest: none
tags: [issue, hughes, high, core]
layer: [accounting]
---

# HUG-05 · Domestic reverse charge on Calloway & Pike work

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[hughes]] | high | rule | [[routes#Close]] | core | — |

Calloway & Pike are VAT-registered (GB901618111) and CIS-registered, and are **not the end user**, so the domestic reverse charge applies: Sam charges **no output VAT**, and the invoice must split labour and materials.

**Verify:** Sam's invoices to them don't charge VAT, Box 1 excludes them and Box 6 includes the net. Also check whether Brixmoor (residential refurbishment) qualifies too.

## Evidence
- `data/keane-keith-pack/firm/inbox/20260907-0842-185-hughes-cp-order.eml`
- `data/keane-keith-pack/clients/hughes/sales-invoices/`
- `data/keane-keith-pack/clients/hughes/contracts/`

## Rules
[[domestic-reverse-charge-construction]]

## Checklist
VAT #8 (see [[checklists]])
