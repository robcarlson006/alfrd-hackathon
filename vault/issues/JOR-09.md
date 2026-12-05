---
type: issue
id: JOR-09
client: jordan-lee
severity: low
kind: rule
route: close
status: core
ask: none
side_quest: none
tags: [issue, jordan-lee, low, core]
layer: [accounting]
---

# JOR-09 · One account for business and personal; a USD account

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[jordan-lee]] | low | rule | [[routes#Close]] | core | — |

Foundry (GBP) mixes business and personal spending. Creekway FX (USD) receives Parallax wires, pays USD software and rendering, and transfers GBP to Foundry. Transfers between them aren't income. Convert USD consistently.

## Evidence
- `data/keane-keith-pack/clients/jordan-lee/bank/`
- `data/keane-keith-pack/clients/jordan-lee/usd/`

## Rules
[[personal-vs-business-expenses]] · [[fx-hmrc-monthly-rates]]

## Checklist
Closing #10, Closing #22 (see [[checklists]])
