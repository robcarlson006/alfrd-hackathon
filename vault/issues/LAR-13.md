---
type: issue
id: LAR-13
client: larkhall
severity: high
kind: rule
route: close
status: core
ask: none
side_quest: none
tags: [issue, larkhall, high, core]
layer: [accounting]
---

# LAR-13 · Mixed VAT rates: beans 0%, hot drinks 20%, machine rental and consumables 20%

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[larkhall]] | high | rule | [[routes#Close]] | core | — |

- Market stall: `Category` = Hot Drinks (20%, VAT = **1/6** of the gross) vs Coffee Beans (0%).
- Wholesale: beans 0%; machine rental £95 + 20% on the first invoice of the month; cups, filters and syrups 20%.
- Online (Stripe): bean bags and subscriptions 0%.
- Rent: no VAT (the landlord hasn't opted to tax).

This is the core of Box 1 and Box 6. The cash share at the market (~30%) needs a documented split.

## Evidence
- `data/keane-keith-pack/clients/larkhall/till/`
- `data/keane-keith-pack/clients/larkhall/sales-invoices/`
- `data/keane-keith-pack/clients/larkhall/PROFILE.md`

## Rules
[[vat-food-and-hot-drinks]]

## Checklist
VAT #5, VAT #6 (see [[checklists]])
