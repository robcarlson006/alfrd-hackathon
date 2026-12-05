---
type: issue
id: LAR-14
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

# LAR-14 · Stripe payouts: net of fees, UTC timestamps, quarter-end clearing

| Client | Severity | Kind | Route | Status | Ask |
|---|---|---|---|---|---|
| [[larkhall]] | medium | rule | [[routes#Close]] | core | — |

Weekly Friday payouts (Fri–Thu), fee 1.5% + 20p. `net = gross - fee`; refunds have a negative gross. Timestamps are **UTC**: a charge at 00:30 London time on 1 Oct shows on 30 Sep. The clocks changed on 25 Oct. Black Friday (27 Nov) charges may pay out after 30 Nov.

**Agent should:** split each payout back into sales, refunds and fees, matching `automatic_payout_id` to the bank credit to the penny. Worked example in the handbook: £1,838.60 = £1,920.00 sales − £45.00 refund − £36.40 fees.

## Evidence
- `data/keane-keith-pack/clients/larkhall/stripe/`
- `data/keane-keith-pack/clients/larkhall/bank/`

## Rules
[[platform-payout-gross-up]]

## Checklist
Closing #8, Closing #9, VAT #9 (see [[checklists]])
