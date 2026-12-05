---
type: issue
id: LAR-16
client: larkhall
severity: medium
kind: rule
route: close
status: core
ask: none
side_quest: none
tags: [issue, larkhall, medium, core]
layer: [accounting]
---

# LAR-16 · USD exports and green coffee: HMRC rates, fees, waybills

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[larkhall]] | medium | rule | [[routes#Close]] | core | — |

- Halfmoon (Brooklyn) is invoiced monthly in USD and received in GBP minus a £7 fee. It's zero-rated **only** with a commercial invoice and a Dashline waybill (LCR-1220, -1246, -1273).
- Meridian and Altiplano green coffee bills are in USD, paid with an FX spread plus a £9.50 fee.
- Use HMRC monthly rates for VAT values, and post FX differences and fees separately.

## Evidence
- `data/keane-keith-pack/clients/larkhall/exports/`
- `data/keane-keith-pack/clients/larkhall/bills/`
- `data/keane-keith-pack/reference/exchange_rates/`

## Rules
[[vat-exports-of-goods]] · [[fx-hmrc-monthly-rates]]

## Checklist
Closing #10, VAT #7 (see [[checklists]])
