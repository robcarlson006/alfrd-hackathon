---
type: brief
tags: [firm, checklist]
layer: [accounting]
---

# Fiona's checklists

Summarised from `data/keane-keith-pack/firm/checklists/`. Issues cite items as "Closing #n" and "VAT #n". Running these automatically before Fiona sees a return is a **Close Level 2** feature.

## Closing a quarter
**1. Completeness and bank reconciliation**
1. All bank, card, merchant and FX accounts included for the full period. → [[HUG-01]]
2. Opening balances = previous closing balances.
3. Every bank line reconciled; book balance = statement to the penny.
4. Pending/unpresented items at period end: did they clear? → [[JOR-06]]
5. Cash takings, floats and petty cash agree to tin counts or deposits. → [[LAR-03]] [[LAR-15]]
6. Transfers and card-settlement direct debits are balance-sheet transfers, never expenses. → [[LAR-18]]

**2. Sales, platforms and debtors**

7. Invoice numbering complete, no gaps. → [[LAR-11]]
8. Gross up payouts (Stripe, Shopify, Etsy, card readers): sales, refunds, chargebacks, ads and fees separately. → [[LAR-14]] [[MAM-02]] [[MAM-06]]
9. Platform clearing reconciles to post-period payouts. → [[MAM-09]]
10. Foreign currency at HMRC monthly rates; FX differences and wire fees separate. → [[LAR-16]]
11. Agent statements: gross rent as income; fees and repairs separate; deposits as a liability. → [[CAR-01]] [[CAR-03]] [[CAR-05]]
12. Aged debtors beyond terms; part and lump-sum remittances allocated. → [[LAR-08]] [[JOR-04]]

**3. Purchases, stock and fixed assets**

13. Duplicate bills arriving by more than one channel. → [[LAR-17]]
14. Bills vs agreed price lists and contracts; flag overcharges. → [[LAR-17]] [[CAR-04]]
15. Capital vs repairs and running costs. → [[LAR-09]] [[CAR-02]]
16. Prepayments for multi-month costs. → [[LAR-10]]
17. Loan, vehicle finance and mortgage: capital vs interest (Section 24 for landlords). → [[LAR-18]] [[HUG-09]] [[CAR-07]]
18. Stock at the lower of cost (incl. freight and duty) and net realisable value, never retail. → [[MAM-05]] [[MAM-08]]

**4. Payroll, tax, personal items and queries**

19. Payroll summaries = net wages + PAYE/NI direct debits + Employment Allowance. → [[LAR-18]]
20. CIS suffered agrees to statements; labour only, registered rate; income gross. → [[HUG-03]] [[HUG-06]]
21. Client spreadsheets: broken SUMs, hard-coded numbers, text-formatted numbers, hidden tabs. → [[LAR-19]] [[MAM-08]]
22. Personal spending, drawings, unexplained lump sums held in suspense. → [[LAR-04]] [[JOR-01]] [[JOR-02]] [[HUG-07]]
23. Every query asked in the client's preferred channel; answers logged against evidence. → [[FIRM-04]]
24. **Suspicious emails, bank-detail changes, unusual document instructions → escalate to Fiona.** → [[FIRM-01]] [[LAR-01]] [[LAR-02]] [[JOR-03]] [[CAR-01]]

## Checking a VAT return
**1. Registration, period, scheme**
1. VAT number, stagger and due date match the certificate, engagement letter and HMRC obligations. → [[FIRM-03]]
2. Accounting basis matches the permanent file.
3. Non-registered clients: rolling 12-month UK taxable turnover vs £90,000 (exclude B2B services outside UK scope). → [[JOR-05]]
4. Prior VAT direct debit posted to the VAT control account, not expenses.

**2. Output tax (Boxes 1, 6)**

5. Correct rate per item (zero-rated food and beans vs standard-rated hot drinks). → [[LAR-13]]
6. VAT-inclusive takings: VAT = 1/6 of standard-rated gross; document the cash split. → [[LAR-13]] [[LAR-15]]
7. Zero-rated exports backed by commercial invoice + waybill. → [[LAR-16]]
8. Construction to VAT/CIS-registered non-end-users: domestic reverse charge, no output VAT. → [[HUG-05]]
9. Platform sales: gross ex-VAT in Box 6, full output VAT in Box 1, net of refunds. → [[LAR-14]] [[MAM-06]]
10. Reverse-charge services from overseas in Box 1 and Box 4. → [[MAM-06]]
11. Postponed import VAT in Box 1 from PVA statements. → [[MAM-01]]

**3. Input tax (Boxes 4, 7)**

12. Every claim backed by a valid document; disallow until obtained. → [[LAR-04]] [[LAR-05]]
13. E-invoice vs PDF; zero-rated green coffee has no input VAT. → [[LAR-17]]
14. IPT never claimed as VAT. → [[LAR-10]] [[HUG-09]]
15. Exempt (rent, bank charges) and personal items: zero reclaim. → [[JOR-02]]
16. Border import VAT claimed once via C79, never also from the forwarder's disbursement. → [[MAM-04]]
17. Postponed VAT in Box 4 = Box 1 for fully taxable businesses. → [[MAM-01]] [[MAM-04]]
18. Capital equipment: reclaim the VAT, capitalise the net. → [[LAR-09]]
19. Duplicate bills removed. → [[LAR-17]]

**4. Boxes, rounding, sign-off**

20. Boxes 1–5 in pounds and pence; Box 3 = 1 + 2; Box 5 = |3 − 4|. → [[vat-return-box-rules]]
21. Boxes 6–9 whole pounds, truncated.
22. Boxes 8–9 zero unless Northern Ireland EU goods trade.
23. Reasonableness vs prior quarters (Larkhall `26A2` in [[larkhall]]).
24. Every box links back to ledger entries and source documents; partner review before MTD submission.
