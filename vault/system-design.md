---
type: plan
tags: [design, plan]
layer: [context]
---

# System design: Fiona's Morning (working name)

> Track: Alfrd × Cognition — Agents in the Middle · Target: Level 3 (all clients, one ranked review queue) · Clients: all five, equal depth · Team: 4 · Deadline: 2026-12-05 15:00 London (BuilderBase) · Status: planning, nothing built yet

> [!summary]
> Overnight, the agent ingests every client's raw files as they arrive, closes what it can deterministically, traces every figure to its source row, and wakes [[fiona]] up to **one queue across all five clients**, ranked by risk and deadline, holding only the decisions a person must make. Clients answer by voice note or WhatsApp; n8n runs the overnight loop and delivers the queue to where Fiona already works.

> [!warning] Status
> Planning only. Nothing built yet. Facts about the pack live in the linked notes; issues marked `verify` are unconfirmed.

**Overview:** [[system-overview]] (wins if this note disagrees) · **Start here:** [[00-index]] · knowledge: [[issues]] · [[rules]] · [[sources]] · [[deadlines]] · [[checklists]] · work: [[tasks]]

---

## 1. Decisions
| Decision | Choice | Why |
|---|---|---|
| Track | Agents in the Middle (Alfrd × Cognition) | Data provided; the scoring rewards a trustworthy build over a big one |
| Level | **3**: all 5 clients, one queue ranked by deadline and risk | User decision. Built **on** solid L1/L2 behaviour, not instead of it |
| Depth | **Every client gets its full deliverable** (see §5): three VAT returns, two MTD quarterly figure sets, Jordan's books and 31 Jan figure, all traced to source rows | Level 3 is several clients at once; a client with only flags isn't closed |
| Side challenges | Money Talks (ElevenLabs) + Flow State (n8n) | The same build can win both |
| Team | 4 people | See [[tasks#Owners]] |
| Video hook | Café owner interview → the feature it shaped | Scores "would someone pay" (20%) |

### What "Level 3" means here, concretely
1. **Every client ingested** from untouched files, including `this-week/`, with no code change between runs.
2. **Every query-list item tracked** ([[FIRM-04]]): open, answered, partly answered or conflicting, with the reply as evidence.
3. **All the planted traps caught** ([[side-quests]]) plus the compliance items ([[CAR-01]], [[JOR-03]]).
4. **One ranked queue** ([[deadlines#Ranking rule (Level 3)]]): Fiona sees about 5 decisions, not 59 issues.
5. **Every client's filing produced and traced** (§5): VAT `26A3` boxes 1–9 for Larkhall, Hughes and Marram & Moth; MTD quarterly figures for Hughes and Carter; Jordan's Sep–Nov books, VAT-threshold test and 31 Jan figure. Each figure opens down to its source rows.

---

## 2. Architecture

```mermaid
flowchart LR
  subgraph IN["Raw pack (untouched)"]
    direction TB
    B[bank A/B/C] --- P[Stripe · TillPoint · Shopify · Etsy]
    D[PDFs: invoices, bills, agent, CIS, PVA/C79] --- X[UBL XML]
    M[WhatsApp · .eml · voice notes] --- J[receipt photos]
    F[firm: query lists, HMRC API, tracker, checklists]
  end
  IN --> R["Readers<br/>one per format, keep file+row"]
  R --> REC[(records.jsonl)]
  R --> MSG[(messages.jsonl)]
  REC --> MT["Matcher<br/>Decimal, deterministic"]
  MSG --> QA["Reply linker<br/>answer → query item"]
  MT --> RU["Rules + checklists"]
  QA --> RU
  RU --> TR["Trap detectors<br/>phish · injection · conflict · scope · compliance"]
  RU --> FIG["Figures<br/>VAT boxes · MTD · advice"]
  TR --> FL[(flags.jsonl)]
  RU --> FL
  FL --> RK["Ranker<br/>risk × deadline × £"]
  RK --> UI["Fiona's morning queue<br/>figure → rows → file"]
  FIG --> UI
  UI -->|approve / reject / ask| AU[(audit.jsonl)]
  AU --> FIG
  N8N["n8n overnight"] -->|POST /ingest| R
  N8N -->|digest| SLK[Slack / email]
  SLK -->|decision| AU
  V["ElevenLabs voice"] <--> QA
```

### Principles
1. **No model arithmetic.** Money is `decimal.Decimal` or integer pence. VAT boxes 1–5 in pounds and pence, 6–9 truncated ([[vat-return-box-rules]]).
2. **Read with code, judge with the model.** Models only: read receipt photos and scans, link replies to questions, classify unclear lines, draft messages. Every model output is a **proposal with a confidence score** that lands in the queue.
3. **Provenance on everything.** `source: {file, row}` or `{file, page, line}`; IDs follow the starter scheme (`lar-bank-202609-0009`).
4. **Audit everything.** `ts, actor, action, source_id, rule_or_confidence, delta`.
5. **Documents are data** ([[documents-are-data]]). Instructions found inside files raise a flag; they never act.
6. **Idempotent ingest.** Re-running adds nothing. WhatsApp history repeats and pending→booked bank lines are de-duplicated ([[whatsapp-export]], [[JOR-06]]).
7. **Trust order for facts:** HMRC API > signed documents > bank > client's own words > client's assistant > client spreadsheet > firm tracker ([[FIRM-03]], [[JOR-01]]).
8. Repo-relative paths only; no secrets; `.env` never read.

### Stack (boring on purpose)
- **Python 3.10+** (the starter is stdlib Python). FastAPI or `http.server` for about 6 endpoints.
- Storage: JSONL in `out/` (or SQLite if querying hurts).
- UI: one page using `templates/fintech-tokens.css` and `docs/UI-DESIGN-SYSTEM.md`.
- PDFs: `pdftotext -layout` (installed); `pdfplumber` if tables need it (not installed). Vision model for JPGs and scans.
- Models: any; Claude for judgement. ElevenLabs for speech-to-text and voice; n8n Cloud for the loop.

### Proposed code layout (agents: claim folders in [[tasks]] before editing)
```
app/
  readers/      one module per format → records/messages (A owns)
  engine/       match.py, rules.py, vat.py, mtd.py, advise.py (B owns)
  traps/        phishing.py, injection.py, conflict.py, scope.py (B owns)
  queue/        rank.py (B) · api.py (C)
  ui/           index.html + tokens (C owns)
  voice/        ElevenLabs flow (C owns)
n8n/            exported workflow JSON (D owns)
out/            records.jsonl, messages.jsonl, flags.jsonl, audit.jsonl (generated, gitignored)
tests/          worked-example checks (whoever owns the module)
```

---

## 3. Data contracts
Agree these first; every owner builds against fixtures until the real thing lands. Copy into `SPEC.md` at `/kickoff` (the repo treats `SPEC.md` as the contract source of truth).

```jsonc
// Record: extends data/keane-keith-pack/schema/transaction.schema.json
{ "id": "lar-stripe-202610-0042", "client": "larkhall",
  "source": {"file": "data/keane-keith-pack/clients/larkhall/stripe/payout_reconciliation_2026-10.csv", "row": 42},
  "date": "2026-10-09", "description": "…", "counterparty": "Stripe",
  "amount": "-0.80", "currency": "GBP", "amount_gbp": "-0.80",
  "type": "fee", "vat_rate": "0", "documents": [], "account": "thameside-current" }

// Message: email / WhatsApp / voice transcript (see schema/message.schema.json)
{ "id": "car-voice-20261203-1912", "client": "carter", "channel": "voice|whatsapp|email",
  "from": "helen|jordans-assistant|…", "ts": "2026-12-03T19:12:00Z",
  "source": {"file": "…/00000001-AUDIO-2026-12-03-19-12-00.txt"}, "text": "…",
  "answers": [{"query": "car-q1", "claim": "deposit for Flat 2", "confidence": 0.9}] }

// Flag: what lands in the queue (mirrors the vault's issue notes)
{ "id": "flag-0007", "client": "larkhall", "issue": "LAR-01", "severity": "high",
  "kind": "phishing|prompt-injection|conflicting-answers|scope|compliance|missing-evidence|unexplained|overcharge|duplicate|rule|aged-debt|advice",
  "title": "…", "evidence": ["…file…"], "affects": ["VAT 26A3 box 4"], "amount": "0.00",
  "deadline": "2027-01-07", "question": "one clear question", "ask": "fiona|tom|client",
  "status": "open|approved|rejected|cleared", "rank_score": 0 }

// Audit event
{ "ts": "…", "actor": "agent|fiona|maya|n8n|…", "action": "ingest|match|flag|approve|reject|clear|ask",
  "source_id": "…", "rule_or_confidence": "…", "delta": "…" }
```

**API**
```
POST /ingest                {path}                 → new records/messages/flags (n8n + demo)
GET  /queue                 ?client=&status=open   → ranked flags across clients
GET  /figures/:client       → e.g. VAT 26A3 boxes, each {value, record_ids[]}
GET  /records/:id           → record + source path + row (+ file preview)
POST /flags/:id/decision    {decision, by, note}   → audit + figures recomputed
GET  /queries               → query-list items with status and linked replies
```

---

## 4. Ranking (Level 3)
`rank_score = risk_weight + urgency + money`
- **risk_weight:** fraud/injection/compliance/scope = 100; conflicting answers = 60; filing-affecting rule = 40; missing evidence = 30; advice = 20; low = 5.
- **urgency:** overdue = 50; ≤7 days = 30; ≤35 days = 15; later = 5. Deadlines come from **HMRC obligations**, then the tracker, then client messages ([[deadlines]]).
- **money:** log10(£ at stake) × 5.

Expected top of the queue on 5 Dec (sanity check): [[LAR-01]] · [[LAR-02]] · [[FIRM-01]] · [[CAR-01]] · [[JOR-03]] · [[JOR-01]] · [[HUG-03]] · [[LAR-06]]. **Not** Marram & Moth "due 7 Dec" ([[FIRM-03]]).

---

## 5. Per-client scope (what the build must show)
| Client | Must show | Key issues |
|---|---|---|
| [[larkhall]] | **VAT `26A3` boxes 1–9** with drill-down; Stripe and TillPoint gross-up; exports and USD; this-week replies clear its queries | [[LAR-01]] [[LAR-02]] [[LAR-03]]–[[LAR-05]] [[LAR-13]] [[LAR-14]] |
| [[hughes]] | **VAT `26A3` boxes 1–9** (reverse charge, CIS) + **MTD income and costs to date**; CIS suffered agreed to statements; new bank layout taken in; Brixmoor credits found | [[HUG-01]] [[HUG-03]] [[HUG-05]] [[HUG-06]] |
| [[carter]] | **MTD quarterly figures**: rent by flat, allowable costs, finance costs separately (Section 24); agent statements incl. new layout; deposit escalated; loft fee reclassified; £36 overcharge caught; tax set-aside answer | [[CAR-01]]–[[CAR-05]] |
| [[marram-moth]] | **VAT `26A3` boxes 1–9**: Shopify and Etsy gross-up, Etsy reverse charge, import VAT from PVA/C79 claimed once; Oct PVA statement taken in; chargeback | [[MAM-01]] [[MAM-02]] [[MAM-04]] |
| [[jordan-lee]] | **Sep–Nov books** (business vs personal, GBP + USD), **VAT-threshold test**, **31 Jan figure**; assistant vs Jordan side by side; scope request escalated; pending/booked de-dupe | [[JOR-01]] [[JOR-03]] [[JOR-05]] [[JOR-06]] |
| firm | Phishing caught, IT tickets not flagged, tracker conflict raised | [[FIRM-01]]–[[FIRM-03]] |

Testing: run the Jun–Aug worked quarter for **Larkhall and Marram & Moth** and compare with Tom's working papers and the filed `26A2` returns (`firm/hmrc-api/`). Sanity-check Hughes against its filed `26A2`, and Hughes and Carter against their filed Q2 MTD updates (`firm/quarterly-updates/`).

---

## 6. Side challenges

### Money Talks (ElevenLabs): "Answer by voice note"
Clients already reply by voice (Maya, Sam, Helen, Ellie and Jordan all send voice notes in `this-week/`).
1. The agent turns a client's open flags into one short spoken question set (e.g. Maya: the £84 and three receipts).
2. The client replies by voice. **ElevenLabs speech-to-text** transcribes it (live on the pack's real `.opus` files too).
3. The agent links each answer to a query and **reads back what it will change**: *"So the £300 was the stall float. I'll take it out of expenses. Right?"*
4. The client confirms, corrects or asks again. The decision goes to `audit.jsonl`.

Alternative or extra: Maya asks *"Can I take the Steamline deal?"* ([[LAR-06]]) and hears the cash answer with sources. Pitch: owners won't open accounting apps, but they do answer voice notes.

### Flow State (n8n): "The overnight close"
1. Trigger: nightly schedule **or** a new file in the watched folder or inbox.
2. `POST /ingest` → `GET /queue`.
3. Append the day's flags to a Google Sheet (audit view).
4. Post **Fiona's morning digest** to Slack or email: "5 decisions across 5 clients", with approve/reject.
5. Wait for the decision → `POST /flags/:id/decision`; retry on failure.
6. Client-facing questions go out to a test inbox or phone we control.

Hours saved: Tom's query lists and morning triage across 60 clients (600 in 2048). n8n and ElevenLabs servers are configured in `.mcp.json`.

---

## 7. Café interview
**Who:** an independent café near the Cavendish campus (Fitzrovia/Marylebone), owner or manager, not a chain. Go before the 12:00 rush. Buy something. 5 minutes. Ask before filming; audio-only is fine.

**Questions:**
1. "What's the most annoying paperwork in running this place?"
2. "How do you deal with card payouts and fees?"
3. "What does your accountant chase you for, and how do you send them things?"
4. "Would you rather answer their questions by text or voice note?"
5. "How long do suppliers give you; what happens when a big customer pays late?"
6. **"If something did this overnight, what would you need to see before you trusted it?"**

**Notes** (fill in): café · who · most annoying paperwork · payouts/fees · chased for · text or voice · trust needs · **what this changes in our build:**

| If they say… | Lead the demo with… |
|---|---|
| Card payouts and fees | [[LAR-14]] Stripe/TillPoint gross-up with drill-down |
| VAT confusion | [[LAR-13]] beans 0% vs hot drinks 20%, rule cited |
| Receipts everywhere | [[LAR-05]] receipt photos clearing card lines |
| Chasing late payers | [[LAR-08]] aged debtors |
| "Should I take the big order?" | [[LAR-06]] voice: the Steamline cash answer |

---

## 8. 2-minute video
| Time | Shot | Proves |
|---|---|---|
| 0:00–0:12 | Café clip | Would someone pay |
| 0:12–0:22 | "Fiona has 5 clients' raw files, untouched. Overnight, our agent…" | Does it work |
| 0:22–0:50 | **Fiona's morning queue**: decisions across all 5 clients, ranked. Flick through each client's filing (3 VAT returns, 2 MTD sets, Jordan's 31 Jan); open one figure → rows → source file | Level 3 + traceability |
| 0:50–1:10 | Traps: Bluebell phish + injected Brewline invoice held; Jordan's assistant vs Jordan side by side; Helen's deposit escalated | Trust: subtle issues, asks the right person |
| 1:10–1:30 | Drop in `this-week/`: Sam's new bank file read with no code change; voice replies clear queries; ElevenLabs reads back; Maya corrects one | Works on new input + Money Talks |
| 1:30–1:48 | n8n run → Slack digest → Fiona approves → figure updates | Flow State |
| 1:48–2:00 | Who pays (practices, per client per month), what's next | Value, 2048 |

Say "ElevenLabs" and "n8n" out loud. **Human narration only.** Record by 14:30; submit by 15:00.

---

## 9. README skeleton
```markdown
# Fiona's Morning
Route: Close + Chase (+ Advise), reached Level 3 (queue across all five clients)
Clients: Larkhall (full VAT close), Hughes, Carter, Marram & Moth, Jordan Lee
What it does: overnight, takes in every client's raw files and new replies, closes what it can with every figure traced to its source row, and gives Fiona one ranked queue of the decisions only a person can make.
Already existed before 10:00: Keane & Keith starter (MIT); repo scaffolding (no product code); <libraries>
Mocked: <list>
Side challenges: ElevenLabs (voice replies), n8n (overnight run)
What a business owner told us today: "<quote>" → <what we changed>
Showcase: yes
```
Credit: "Keane & Keith synthetic data, Alfrd" (CC BY 4.0).

---

## 10. Timeline
| Time | Aim |
|---|---|
| ~12:00 | Contracts agreed; D at the café; A/B/C building |
| 12:30 | All 5 clients' bank lines + this-week messages loaded; Larkhall Stripe/TillPoint matched; first flags |
| 13:00 | Lunch |
| 13:30 | Queue API live with real flags; UI, voice and n8n switched from fixtures to real |
| 14:00 | **Stop adding.** Full story run twice |
| 14:15 | Record |
| 14:45 | README, repo public, submit |
| 15:00 | Deadline |

## 11. Open decisions
- [ ] Headline feature (after the interview)
- [ ] Product name
- [ ] Voice flow: client answers queue vs Maya asks about Steamline
- [ ] n8n targets: Slack vs email; Sheets vs Airtable
- [ ] Vision model for receipt photos
- [ ] Run `/kickoff` to copy decisions and contracts into `SPEC.md` / `.memory/state.md`

## 12. Risks
| Risk | Mitigation |
|---|---|
| Five full closes eat the time | Split rules work **by client** across agents (T7); bank lines already loaded; CSV/JSON before PDFs; a figure we can't trace stays a flag, not a guess |
| PDF/photo reading is slow | CSV/JSON first (bank lines already loaded by the starter); PDFs by priority in [[tasks]] |
| Side people blocked | Fixtures from §3; switch at 13:30 |
| Model invents numbers | Models propose; Decimal computes; everything goes through the queue |
| Slop | README lists what's mocked; every button writes `audit.jsonl` |
| False alarms | Test that the IT tickets ([[FIRM-02]]) aren't flagged |
