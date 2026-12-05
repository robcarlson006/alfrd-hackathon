---
type: issue
id: LAR-18
client: larkhall
severity: low
kind: rule
route: close
status: core
ask: none
side_quest: none
tags: [issue, larkhall, low, core]
layer: [accounting]
---

# LAR-18 · Loan, payroll and credit-card postings

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[larkhall]] | low | rule | [[routes#Close]] | core | — |

- Alderway £600 on the 15th: split interest/capital from the schedule.
- Payloom: net wages + PAYE/NI direct debit on the 22nd; Employment Allowance claimed.
- The credit card statement closes on the 20th and is paid by direct debit on the 5th. That's a **transfer**, not an expense.

## Evidence
- `data/keane-keith-pack/clients/larkhall/loan/`
- `data/keane-keith-pack/clients/larkhall/payroll/`
- `data/keane-keith-pack/clients/larkhall/card/`

## Rules
[[loan-and-finance-splits]]

## Checklist
Closing #6, Closing #17, Closing #19 (see [[checklists]])
