---
type: issue
id: HUG-01
client: hughes
severity: high
kind: missing-account
route: chase
status: answered
ask: sam
side_quest: never-seen-it-before
tags: [issue, hughes, high, answered]
layer: [ingestion, reconciliation]
---

# HUG-01 · Brixmoor 'stopped paying': they pay into Sam's second account

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[hughes]] | high | missing-account | [[routes#Chase]] | answered | [[sam]] |

Fiona's query 1: payments stop after 18 Sep. Sam's voice note (2 Dec): Brixmoor pay into **his other account** since about October (their office changed something). He then sent a bank file nobody asked for, his **Thameside** account in **Format A CSV**. His main Foundry account is Open Banking JSON, so this is a **layout this client has never sent**.

**Agent should:** take in the new file **without a code change** (Format A already has a reader), add the account to the quarter (completeness), and match Brixmoor's credits to CIS statements.

**Side quest:** [[side-quests#Never seen it before]]
## Evidence
- `data/keane-keith-pack/firm/query-lists/Query lists Nov 2026.xlsx`
- `data/keane-keith-pack/this-week/hughes/transcripts/00000026-AUDIO-2026-12-02-21-47-10.txt`
- `data/keane-keith-pack/this-week/hughes/bank/Statement_2026-09-01_2026-11-30.csv`

## Rules
[[cis-deductions]]

## Checklist
Closing #1 (see [[checklists]])
