---
type: client
client: larkhall
tags: [client]
layer: [context]
---

# Larkhall Coffee Roasters Ltd

> Legal form: limited company · VAT: GB901234511 (quarterly, Feb/May/Aug/Nov, invoice basis) · Period: 26A3 (1 Sep–30 Nov 2026), due 7 Jan 2027 · ID prefix: lar

Coffee roaster in Stockwell. Director: [[maya]]. Profile: `data/keane-keith-pack/clients/larkhall/PROFILE.md`. The café interview maps onto it, so it opens the video; it gets the same depth as every other client.

## Set-up
- Limited company, year end 31 March, FRS 105 accruals. Company no. 98412031.
- VAT standard, invoice basis. **Period `26A3`** open; last filed `26A2` (Box 1 £3,436.27 · Box 4 £1,904.10 · Box 5 £1,532.17 · Box 6 £104,679 · Box 7 £63,187), useful for a reasonableness check.
- Payroll: 2 part-timers through Payloom, Employment Allowance claimed. PAYE due on the 22nd.
- Thameside current account ([[bank-format-a]]); credit card ending 5678 ([[bank-format-c]], closes on the 20th, paid by direct debit on the 5th).
- Loan: Alderway £600 on the 15th. Insurance: Harbourside from 1 Oct (with IPT). Rent: £2,200 on the 1st, **no VAT**.

## Sales channels
| Channel | Source | VAT |
|---|---|---|
| Wholesale, 14 cafés, 30-day terms | sales invoice PDFs, remittances, bank | beans 0%; machine rental £95 and consumables 20% |
| Online shop | [[stripe-reports]] | 0% |
| Brixton Saturday market | [[tillpoint-export]] (card ~70%) + cash tin (~30%, banked Tuesdays) | hot drinks 20% (1/6); beans 0% |
| Export to Halfmoon, Brooklyn (USD) | invoices, commercial invoice, waybill | 0% with proof |

Rules: [[vat-food-and-hot-drinks]] · [[vat-exports-of-goods]] · [[platform-payout-gross-up]] · [[fx-hmrc-monthly-rates]]

## How the evidence links up (from DATA_MAP)
- Wholesale: invoice → bank credit → remittance → `Sales` tab → `Cafes` tab terms.
- Online: Stripe activity → payout reconciliation → Friday bank credit → `Online` tab.
- Market: TillPoint CSV → next-working-day card settlement; cash tin → Tuesday deposit → `Market` tab.
- Export: USD invoice → waybill + commercial invoice → GBP receipt less £7 → HMRC monthly rate.
- Suppliers: price list → bill (+ UBL XML for Bluebell) → payment (USD: FX spread + £9.50) → `Green coffee`, `Costs`, `VAT` tabs.
- Last quarter: Tom's Jun–Aug working papers → filed `26A2` → HMRC direct debit on 12 Oct.

## Data
`clients/larkhall/`: bank 3 · stripe 6 · till 3 · sales-invoices 75 · remittances 20 · bills 46 (+ Bluebell XML) · receipts 63 · card 3 · exports 6 · payroll 9 · loan 1 · insurance 2 · price-lists 2 · email 43 · whatsapp 1 · spreadsheet 1.

`this-week/larkhall/`: voice note (the £300 float), WhatsApp (2 receipt photos, "no idea about the £84"), the Steamline email.

`worked-examples/larkhall/`: the closed Jun–Aug quarter, with **Tom's working papers**. Use it as a test: run the engine on Jun–Aug and compare.

## Issues
**Traps:** [[LAR-01]] fake bank details · [[LAR-02]] invoice with AI instructions

**Chase:** [[LAR-03]] £300 float (answered) · [[LAR-04]] £84 (open) · [[LAR-05]] 5 receipts (2 answered) · [[LAR-08]] late payers

**Advise:** [[LAR-06]] Steamline deal · [[LAR-07]] sales up, bank down

**Close (core):** [[LAR-13]] mixed VAT rates · [[LAR-14]] Stripe · [[LAR-16]] USD/exports · [[LAR-09]] grinder · [[LAR-10]] insurance · [[LAR-18]] loan/payroll/card

**Verify:** [[LAR-11]] new invoice template · [[LAR-12]] steam wand repair · [[LAR-15]] market cash · [[LAR-17]] duplicates and overcharges · [[LAR-19]] Maya's spreadsheet

## Deadlines
PAYE 22 Dec · Companies House accounts **31 Dec** · Corporation Tax **1 Jan** · VAT `26A3` **7 Jan** (DD 12 Jan) · Steamline quote **11 Dec** (business deadline, [[LAR-06]]). See [[deadlines]].
