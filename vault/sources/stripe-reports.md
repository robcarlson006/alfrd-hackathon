---
type: source
tags: [source-format]
layer: [ingestion]
---

# Stripe reports

**Used by:** Larkhall

`payout_reconciliation_*` + `balance_change_from_activity_*`. **UTC times.** `net = gross - fee`. Group by `automatic_payout_id` to match the bank.

Full spec: `data/keane-keith-pack/DATA_DICTIONARY.md`
