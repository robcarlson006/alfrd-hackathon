---
type: client
client: marram-moth
tags: [client]
layer: [context]
---

# Marram & Moth Ltd

> Legal form: limited company · VAT: GB901261911 (quarterly, Feb/May/Aug/Nov, invoice basis) · Period: 26A3 (1 Sep–30 Nov 2026), due 7 Jan 2027 · ID prefix: mam

Prints, ceramics and homeware from Margate, sold on Shopify and Etsy. Director: [[ellie]]. Profile: `data/keane-keith-pack/clients/marram-moth/PROFILE.md`.

## Set-up
- Limited company, year end 31 January, FRS 105. Accounts filed 14 Sep; Corporation Tax paid 29 Oct.
- VAT standard, invoice basis, **period `26A3`** (the deadline tracker wrongly says Aug–Oct, due 7 Dec: [[FIRM-03]]).
- Thameside bank ([[bank-format-a]]).
- **Imports**: Olaria Atlantica (Lisbon, EUR, ceramics), Lino Baltic (Vilnius, EUR, linen), Jaipur Block Print (India, USD, cotton), all through **Seabright Freight** (customs broker). Import VAT is postponed (PVA statement) or paid at the border (C79).
- UK supplier Inkwell Print Studio (20% VAT). Kraftbox, Parcelwise, Studio Supplies, Cloudmail, Pixelframe.

## Sales channels
| Channel | Source | Notes |
|---|---|---|
| Shopify (online + POS at the makers' market) | [[shopify-exports]] | payouts 3 working days; chargebacks show as negative payouts |
| Etsy | [[etsy-statements]] | Monday deposits; fees invoiced under the reverse charge ([[MAM-06]]) |

Rules: [[platform-payout-gross-up]] · [[postponed-import-vat-and-c79]] · [[reverse-charge-overseas-services]] · [[fx-hmrc-monthly-rates]]

## How the evidence links up
Shopify: orders → payment transactions → payouts → bank.
Etsy: sale, fee, marketing and refund rows → Monday deposit → bank → monthly reverse-charge VAT invoice.
Imports: supplier invoice (EUR/USD) → Seabright freight invoice + customs entry (**MRN**, value, duty, VAT method) → PVA statement or C79 → VAT Boxes 1, 4, 7 → closing stock cost.

## Data
`clients/marram-moth/`: bank · shopify · etsy · suppliers · freight · pva · c79 · stock `Stocktake 30 Nov 2026.xlsx` · bills · receipts · email (31) · whatsapp (Android style).

`this-week/marram-moth/`: voice note (chargeback, Lisbon mugs, couldn't log in), **`pva/PVA_Statement_2026-10.pdf`** (sent 4 Dec).

`worked-examples/marram-moth/`: the closed Jun–Aug quarter (includes the "Three things and your VAT return is done" message, the Chase example).

## Issues
**Chase:** [[MAM-01]] October PVA statement (answered 4 Dec) · [[MAM-02]] −£23.50 chargeback (answered) · [[MAM-03]] Lisbon mugs (answered)

**Close:** [[MAM-04]] import VAT claimed once · [[MAM-05]] 12% duty on Jaipur goods · [[MAM-06]] Etsy reverse charge · [[MAM-08]] stock at cost · [[MAM-09]] Black Friday clearing

**Advise:** [[MAM-07]] Etsy vs Shopify

**Firm:** [[FIRM-03]] wrong deadline in the tracker

## Deadlines
VAT `26A3` **7 Jan 2027** (per HMRC, not the tracker's 7 Dec) · Confirmation statement 4 Mar · VAT `26A4` 7 Apr. See [[deadlines]].
