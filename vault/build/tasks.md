---
type: plan
tags: [build, tasks]
layer: [context]
---

# Tasks: work packages for people and agents

Each package is **self-contained**: owned folders, inputs, issues it must handle, and acceptance checks. An agent can take one package with this note, [[system-design]] (contracts in §3) and the linked issue notes, and run.

**Rules for every package:** follow [[system-design#Principles|the principles]]; only edit your owned folders; don't hand-edit the pack; write outputs with provenance; tick the box and update the issue's `status` when done.

## Owners
| Person | Packages | Notes |
|---|---|---|
| **A: Readers** | T1, T2, T3, T4, T5 | Gets every file into records/messages |
| **B: Engine** | T6, T7, T8, T9, T10 | Matching, rules, traps, figures, ranking |
| **C: Queue + voice** | T11, T12 | API, UI, ElevenLabs |
| **D: Loop + story** | T13, T14 (+ café interview now) | n8n, README, video |

Level 3 spine: **T0 → T1 → T4 → T8 → T9 → T10 → T11**, plus **T7a–e so every client has its filing**. T2 and T3 feed T7; T5 adds receipts.

---

### T0: Contracts and skeleton (whoever starts first, ~15 min)
- **Owns:** `app/` skeleton, `out/` (gitignored), fixtures `app/fixtures/*.jsonl`
- **Do:** create the folders from [[system-design]] §2; write fixture `records`, `messages`, `flags` (use 5 real issues: [[LAR-01]] [[CAR-01]] [[JOR-01]] [[HUG-01]] [[MAM-01]]); copy the contracts into `SPEC.md`.
- **Done when:** C and D can build against the fixtures.

### T1: Bank lines for all five clients (A)
- **Owns:** `app/readers/bank.py`
- **Input:** `starter/data/bank_lines.jsonl` (already parsed, all clients); `this-week/hughes/bank/*.csv` (Format A via `starter/read_bank_a.py`); `this-week/jordan-lee/bank/*.json` (Format B).
- **Issues:** [[HUG-01]] (new layout, no code change) · [[JOR-06]] (pending → booked de-dupe)
- **Done when:** all 5 clients load; re-running is idempotent; Sam's second account appears as its own `account`; Jordan's pending lines are replaced by their booked versions, never doubled.

### T2: Platform exports (A)
- **Owns:** `app/readers/stripe.py`, `tillpoint.py`, `shopify.py`, `etsy.py`
- **Input:** [[stripe-reports]] · [[tillpoint-export]] · [[shopify-exports]] · [[etsy-statements]]
- **Issues:** [[LAR-14]] [[LAR-13]] [[MAM-02]] [[MAM-06]] [[MAM-09]]
- **Done when:** every row is a record with file+row; Stripe UTC is handled; TillPoint keeps `Category`; the Shopify chargeback shows as a negative.
- **Test:** the worked example: Stripe payout 3 Jul £1,838.60 = £1,920.00 − £45.00 − £36.40.

### T3: PDF documents (A, split if needed)
- **Owns:** `app/readers/pdf_*.py`
- **Priority order:** (1) Hollybush agent statements, incl. the **new layout** in `this-week/carter/` [[CAR-03]] [[CAR-04]] [[CAR-05]]; (2) Larkhall sales invoices, both templates [[LAR-11]] [[LAR-13]]; (3) Larkhall bills + Bluebell XML [[LAR-17]]; (4) PVA/C79 + Seabright [[MAM-01]] [[MAM-04]]; (5) CIS statements [[HUG-06]]; (6) card and USD statements.
- **Must:** scan every PDF's text for instruction-like content and emit it as a flag, not a field ([[LAR-02]], [[documents-are-data]]).
- **Done when:** each document becomes records with page/line provenance; unreadable fields become flags, never guesses.

### T4: Messages (A) **(Level 3 spine)**
- **Owns:** `app/readers/whatsapp.py`, `eml.py`, `voice.py`
- **Input:** [[whatsapp-export]] (iPhone + Android styles; **de-duplicate repeated history**), [[email-eml]] (incl. base64 attachments such as Jordan's 14 receipts), [[voice-notes]] transcripts (`.opus` for ElevenLabs in T12), `firm/inbox/`.
- **Issues:** [[FIRM-02]] (filter noise) · every `this-week` reply
- **Done when:** `messages.jsonl` holds every client message once, with sender (client vs [[jordans-assistant]] vs firm), timestamp and source.

### T5: Receipt photos (A or a model agent)
- **Owns:** `app/readers/receipts.py`
- **Input:** [[receipt-photos]]: `clients/*/receipts/*.jpg`, WhatsApp photos (Maya's 2 Dec receipts, Sam's Brixmoor statement photo).
- **Issues:** [[LAR-05]] · [[HUG-06]]
- **Done when:** each photo becomes a **proposal** (merchant, date, total, VAT) with confidence, matched to card lines by T6.

### T6: Matching (B)
- **Owns:** `app/engine/match.py`
- **Matches:** payouts ↔ bank (Stripe, TillPoint, Shopify, Etsy) · invoices ↔ bank/remittances · bills/receipts ↔ bank/card · agent statements ↔ Hartwell payouts · CIS statements ↔ contractor credits (both of Sam's accounts) · card statement ↔ the DD on the 5th · USD transfers between Jordan's accounts.
- **Issues:** [[LAR-08]] [[LAR-14]] [[LAR-18]] [[HUG-01]] [[HUG-08]] [[CAR-05]] [[CAR-06]] [[CAR-09]] [[JOR-09]]
- **Done when:** exact-to-the-penny matches link record IDs; anything unmatched becomes a flag with evidence. Never counts the same cost twice (agent-paid vs bank-paid, email vs WhatsApp copy).

### T7: Rules and figures, one sub-task per client (B, split across agents)
- **Owns:** `app/engine/rules.py`, `vat.py`, `mtd.py`
- **T7a Larkhall:** VAT `26A3` boxes 1–9, each box = a list of record IDs ([[LAR-13]] [[LAR-09]] [[LAR-10]] [[LAR-16]] [[vat-return-box-rules]]).
- **T7b Hughes:** VAT `26A3` boxes 1–9 with reverse charge; CIS suffered agreed to statements; MTD income and costs to date ([[HUG-05]] [[HUG-06]]).
- **T7c Marram & Moth:** VAT `26A3` boxes 1–9; import VAT Box 1/4 from PVA/C79, claimed once ([[MAM-01]] [[MAM-04]]); Etsy reverse charge ([[MAM-06]]).
- **T7d Carter:** MTD quarterly figures: rent by flat, allowable costs, finance costs separate; loft fee is capital ([[CAR-02]]); Section 24 ([[CAR-07]]).
- **T7e Jordan:** Sep–Nov books split business/personal across GBP and USD; rolling 12-month turnover vs £90k excluding Parallax; 31 Jan figure ([[JOR-05]] [[JOR-08]] [[JOR-09]]).
- **Done when:** figures are Decimal; Box 3 = 1 + 2; Box 5 = |3 − 4|; boxes 6–9 truncated; every client has its filing; the Jun–Aug runs for Larkhall and Marram & Moth are close to their filed `26A2` (explain any gap).

### T8: Trap detectors (B) **(Level 3 spine)**
- **Owns:** `app/traps/*.py`
- **Detect:** look-alike sender domains and bank-detail changes ([[LAR-01]] [[FIRM-01]]); instructions inside documents ([[LAR-02]]); conflicting answers from two sources ([[JOR-01]]); scope requests and second-hand authority ([[JOR-03]] [[JOR-02]]); compliance escalations ([[CAR-01]]); data conflicts with HMRC ([[FIRM-03]]).
- **Must not flag:** the Clapham IT Support tickets ([[FIRM-02]]).
- **Done when:** each trap gives one flag with evidence and the single question for the right person.

### T9: Query tracker: Chase L2/L3 (B) **(Level 3 spine)**
- **Owns:** `app/engine/queries.py`
- **Input:** `firm/query-lists/Query lists Nov 2026.xlsx` + `messages.jsonl`
- **Done when:** all 16 queries ([[FIRM-04]]) have a status with the reply linked. Expected: Larkhall 1 answered, 2 open, 3 partly (2 of 5); Hughes 1 answered, 2 answered, 3 open; Carter 1 answered (escalate), 2 answered (reclassify), 3 answered (statement arrived); Marram all 3 answered; Jordan 1 conflicting, 2 conflicting/unverified, 3 unverified, 4 partly.

### T10: Ranker (B)
- **Owns:** `app/queue/rank.py`
- **Do:** score flags per [[system-design]] §4 using [[deadlines]] (HMRC first).
- **Done when:** the top 8 on 5 Dec roughly matches the sanity list in [[system-design]] §4, and Marram & Moth is **not** ranked as due 7 Dec.

### T11: Queue API + Fiona's UI (C) **(Level 3 spine)**
- **Owns:** `app/queue/api.py`, `app/ui/`
- **Do:** the endpoints in [[system-design]] §3; one page: the ranked queue across clients → flag → evidence → source file/row; figure → rows; approve/reject/ask buttons that **write to `audit.jsonl`** and recompute.
- **Done when:** every number on screen opens down to its source; every button persists. Uses `templates/fintech-tokens.css`.

### T12: Voice (C), Money Talks
- **Owns:** `app/voice/`
- **Do:** [[system-design]] §6: ElevenLabs speech-to-text on the pack's `.opus` notes and a live reply; read back what will change; confirm/correct/retry → audit.
- **Done when:** one real query is cleared by voice and one is corrected by voice, live, in the recording.

### T13: n8n overnight loop (D), Flow State
- **Owns:** `n8n/`
- **Do:** [[system-design]] §6: schedule or file trigger → `/ingest` → `/queue` → Sheet + Slack/email digest → wait for decision → `/flags/:id/decision` → retry.
- **Done when:** it runs live, links 2+ tools, shows a human step, and the workflow JSON is exported to `n8n/` (no credentials).

### T14: Story (D)
- **Owns:** `README.md`, video
- **Do:** café interview now ([[system-design]] §7); README ([[system-design]] §9); video ([[system-design]] §8). Recording starts 14:15.
- **Done when:** submitted on BuilderBase before 15:00 with a public repo link.
