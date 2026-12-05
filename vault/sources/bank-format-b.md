---
type: source
tags: [source-format]
layer: [ingestion]
---

# Bank Format B (Open Banking JSON)

**Used by:** Hughes main account, Jordan GBP account

UTF-8 JSON, amounts as positive strings plus `CreditDebitIndicator`. **`Pending` lines have no balance and come back `Booked` with a new `TransactionId`** ([[JOR-06]]). Times are London local with offsets (BST ends 25 Oct). Pre-loaded.

Full spec: `data/keane-keith-pack/DATA_DICTIONARY.md`
