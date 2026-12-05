---
type: client
client: hughes
tags: [client]
layer: [context]
---

# Hughes Build & Renovate

> Legal form: sole trader · VAT: GB901248211 (quarterly, Feb/May/Aug/Nov, invoice basis) · Period: 26A3 (1 Sep–30 Nov 2026), due 7 Jan 2027 · MTD Income Tax: mandated from April 2026 · ID prefix: hug

Builder in Croydon. Proprietor: [[sam]]. Profile: `data/keane-keith-pack/clients/hughes/PROFILE.md`.

## Set-up
- Sole trader. Cash basis for Income Tax; invoice basis for VAT. **MTD for Income Tax** from April 2026 (Q2 update submitted 6 Nov; Q3 due 7 Feb).
- **CIS subcontractor**, 20% standard deductions ([[cis-deductions]]).
- Main bank: Foundry, **Open Banking JSON** ([[bank-format-b]]). **Second account: Thameside, Format A CSV**, which only appears in `this-week/` ([[HUG-01]]).
- Van: Kestrel finance £389 on the 1st. Insurance: Hardhat (with IPT). Trademill trade account settled monthly.

## Customers
| Customer | Terms | VAT |
|---|---|---|
| Calloway & Pike (Contractor A), Sutton office fit-out from Sep | invoice by the 10th, paid on the 23rd, BACS | **domestic reverse charge** ([[HUG-05]]) + CIS |
| Brixmoor Developments (Contractor B), residential refurb | alternate Fridays | CIS; reverse charge? (verify) |
| Homeowners (Patel kitchen, Bennett bathroom, Osei extension…) | deposit + final, Faster Payment | standard 20% |

Rules: [[domestic-reverse-charge-construction]] · [[cis-deductions]] · [[personal-vs-business-expenses]]

## How the evidence links up
Contract jobs: subcontract order → sales invoice (labour/materials split) → Trademill receipts and statements → bank credit (**main or second account**) → CIS deduction statement → `Income` tab → MTD update.
Homeowner jobs: deposit invoice → deposit on bank → final invoice ("Less deposit paid") → balance on bank.

## Data
`clients/hughes/`: bank · cis · contracts · email (15) · hmrc · merchant-statements · receipts · sales-invoices · spreadsheet · van · whatsapp (lots of receipt photos).

`this-week/hughes/`: voice note (answers Brixmoor and Trademill), **new bank file** `bank/Statement_2026-09-01_2026-11-30.csv`.

## Issues
**Chase:** [[HUG-01]] Brixmoor paying into the second account (answered) · [[HUG-02]] £212.40 Trademill (answered) · [[HUG-03]] Calloway & Pike CIS statement (open)

**Advise:** [[HUG-04]] why a contractor paid less

**Close (core):** [[HUG-05]] reverse charge · [[HUG-06]] CIS · [[HUG-08]] deposits · [[HUG-09]] van/insurance · [[HUG-07]] parking fine

## Deadlines
CIS check (month to 5 Nov) **overdue since 19 Nov, awaiting client** · CIS (month to 5 Dec) 19 Dec · VAT `26A3` **7 Jan** ("review CIS and reverse charge before filing") · Self Assessment 31 Jan · MTD Q3 7 Feb. See [[deadlines]].
