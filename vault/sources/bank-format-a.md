---
type: source
tags: [source-format]
layer: [ingestion]
---

# Bank Format A (Lloyds-style CSV)

**Used by:** Larkhall, Marram & Moth, Sam's second account (`this-week/hughes/bank/`)

Windows-1252, CRLF, `DD/MM/YYYY`, separate debit and credit columns, running balance. Reader: `starter/read_bank_a.py`. Pre-loaded in `starter/data/bank_lines.jsonl` (except `this-week/`).

Full spec: `data/keane-keith-pack/DATA_DICTIONARY.md`
