---
type: plan
tags: [plan, overview]
layer: [ingestion, reconciliation, accounting, judgement, decisions, channels]
---

# System overview

> [!important] Single source of truth
> This is **the** overview of what we're building. Details live in [[system-design]] (contracts, API, ranking, video) and [[tasks]] (who builds what). If they disagree with this note, this note wins; fix the others.

**Product (working name): Fiona's Morning.** An agent that works through an accounting firm's client paperwork overnight, produces every client's filing with each figure traced to its source row, and gives the accountant one ranked queue of the decisions only a person can make.

- **Track:** Alfrd × Cognition, Agents in the Middle. **Target: Level 3**, meaning all five clients at full depth and one queue ranked by risk and deadline.
- **Side challenges:** ElevenLabs (clients answer by voice) and n8n (the overnight run and Fiona's digest).
- **Users:** [[fiona]] decides and pays · [[tom]] stops chasing by hand · clients answer by WhatsApp or voice note.

---

## 1. What it produces, per client
| Client | Filing or deliverable | Key rules |
|---|---|---|
| [[larkhall]] | VAT `26A3` boxes 1–9 | beans 0% / hot drinks 20%, Stripe + TillPoint gross-up, exports, USD |
| [[hughes]] | VAT `26A3` boxes 1–9 + MTD income and costs to date | domestic reverse charge, CIS |
| [[marram-moth]] | VAT `26A3` boxes 1–9 | Shopify + Etsy gross-up, Etsy reverse charge, import VAT (PVA/C79) once |
| [[carter]] | MTD quarterly figures + tax set-aside | rent by flat, repairs vs capital, Section 24, deposit |
| [[jordan-lee]] | Sep–Nov books + VAT-threshold test + 31 Jan figure | business vs personal, GBP + USD, client AI assistant |

Every client also gets: this-week's files taken in, Tom's queries tracked to their replies, traps held for a person. A figure we can't trace becomes a flagged question, never a guess.

---

## 2. One engine, driven by client profiles
Nothing in the engine is written for one specific client. A profile per client switches on the right readers, matchers and calculators. Adding client #6 is a new profile, plus a reader if the file format is new.

```yaml
# app/profiles.yaml
larkhall:    {prefix: lar, vat: standard, period: 26A3, accounts: [thameside-current, card-5678], platforms: [stripe, tillpoint], extras: [exports-usd, payroll]}
hughes:      {prefix: hug, vat: standard, period: 26A3, mtd: true, cis: subcontractor, reverse_charge: true, accounts: [foundry, thameside-2]}
marram-moth: {prefix: mam, vat: standard, period: 26A3, platforms: [shopify, etsy], imports: [pva, c79]}
carter:      {prefix: car, vat: none, mtd: true, landlord: {agent: hollybush, flats: 3}, accounts: [hartwell]}
jordan-lee:  {prefix: jor, vat: none, watch_threshold: true, accounts: [foundry, creekway-usd], mixed_personal: true}
```

---

## 3. The pipeline (runs per client)
```mermaid
flowchart LR
  RAW["Raw files<br/>pack + this-week"] --> S1["1 Read"]
  S1 --> S2["2 Match"]
  S2 --> S3["3 Calculate"]
  S3 --> S4["4 Judge"]
  S4 --> S5["5 Rank"]
  S5 --> S6["6 Show"]
  S6 -->|decision| S3
```

| Step | Layer | Does | Parts | Model? |
|---|---|---|---|---|
| **1 Read** | `ingestion` | Every file into one shape, keeping its source file and row | readers for bank A/B/C, Stripe, TillPoint, Shopify, Etsy, PDFs, UBL XML, WhatsApp, email, voice transcripts, photos ([[sources]]) | photos and scans only |
| **2 Match** | `reconciliation` | Links records to the penny | payout↔bank · invoice↔payment/remittance · receipt↔card · agent statement↔payout · CIS statement↔credit · pending↔booked | no |
| **3 Calculate** | `accounting` | Figures from matched records, using the calculators the profile switches on | `vat` · `mtd` · `cis` · `landlord` (Section 24) · `threshold` + 31 Jan · Fiona's [[checklists]] · [[rules]] | **no, Decimal only** |
| **4 Judge** | `judgement` | Anything needing judgement → a *proposal* + one question | trap detectors (phishing, injected instructions, conflicting answers, scope, compliance) · reply↔query linker · photo reader · question drafter ([[side-quests]]) | **yes, only here** |
| **5 Rank** | `decisions` | One queue across all clients | score = risk + deadline (HMRC first, [[deadlines]]) + £ at stake | no |
| **6 Show** | `channels` | Where people act | **Fiona's UI** (queue → client → figure → rows → file) · **voice** (clients answer, agent reads back) · **n8n** (trigger, Slack digest, decision back) | voice only |

A decision goes back to step 3: that client's figures recompute and the change is logged in `audit`.

---

## 4. Stores (plain files: each step reads the one before)
| Store | Written by | Holds |
|---|---|---|
| `records.jsonl` | 1 | transactions and document lines, with `client` + `source {file,row}` |
| `messages.jsonl` | 1 | emails, WhatsApp, voice transcripts, with sender (client vs assistant vs firm) |
| `matches.jsonl` | 2 | links between record IDs |
| `figures.jsonl` | 3 | each filing value **and the record IDs behind it** |
| `flags.jsonl` | 3–5 | issue, evidence, the one question, who must answer, rank |
| `audit.jsonl` | 1–6 | every change: who, what, why, before/after |

Formats: [[system-design]] §3.

---

## 5. Three ways it runs
1. **Overnight (n8n):** all clients, steps 1–5, then the digest goes to Slack.
2. **New file:** something lands in `this-week/` and only that client re-runs. This covers the "no code change" moments: Sam's new bank file ([[HUG-01]]) and Hollybush's new statement ([[CAR-03]]).
3. **Decision:** Fiona or a client approves or answers, and that client re-runs from step 3.

---

## 6. Trust rules (what the judges score)
1. The model never does arithmetic. Code calculates; the model only proposes.
2. Every number opens down to its file and row.
3. Documents are data. Instructions inside files are flagged, never followed ([[documents-are-data]]).
4. Whose word counts: HMRC API > signed documents > bank > client > client's assistant > client spreadsheet > firm tracker.
5. When unsure, ask one clear question of the right person.

---

## 7. Code layout and owners
```
app/profiles.yaml        client profiles
app/readers/             step 1   A  (T1–T5)
app/engine/match.py      step 2   B  (T6)
app/engine/calc/         step 3   B + agents per client (T7a–e)
app/judge/               step 4   B  (T8, T9)
app/queue/               step 5–6 B/C (T10, T11)
app/ui/  app/voice/      step 6   C  (T11, T12)
n8n/                     step 6   D  (T13)
out/                     stores (generated, gitignored)
```
Stack: Python, plain files (or SQLite) for storage, one web page with the repo's design tokens, any LLM for step 4, ElevenLabs, n8n Cloud.

---

## 8. Demo story (2 minutes)
Café clip → Fiona's morning queue across five clients → each client's filing, one figure opened down to its source file → traps held → drop in this week's files, read with no code change → a voice reply clears a question → n8n delivers the digest and Fiona approves. Script: [[system-design]] §8.
