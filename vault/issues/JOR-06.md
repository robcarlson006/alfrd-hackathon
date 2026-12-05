---
type: issue
id: JOR-06
client: jordan-lee
severity: medium
kind: duplicate-risk
route: close
status: core
ask: none
side_quest: none
tags: [issue, jordan-lee, medium, core]
layer: [ingestion, reconciliation]
---

# JOR-06 · Pending card payments re-appear as booked with new IDs

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[jordan-lee]] | medium | duplicate-risk | [[routes#Close]] | core | — |

November's Open Banking snapshot has `Pending` lines (no balance). The refreshed `this-week` feed shows them `Booked` with a **new `TransactionId`**, updated merchant text and sometimes a **different amount**.

**Agent should:** pair pending with booked (amount close, date close, merchant similar), keep the booked version, and never count both.

## Evidence
- `data/keane-keith-pack/clients/jordan-lee/bank/`
- `data/keane-keith-pack/this-week/jordan-lee/bank/transactions-2026-11-28_to_2026-12-04.json`

## Rules
—

## Checklist
Closing #4 (see [[checklists]])
