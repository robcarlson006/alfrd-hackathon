> **Note (1:10 pm, 5 Dec): the product is now called Countersign.** This file still says CloseCall in places. For the latest, read LATEST.md and demo-plan.md.

# CloseCall handoff pack

ALFRD Hackathon, Sat 5 Dec 2026, University of Westminster. Written 12:15 pm, updated 12:40 pm by Claude for Pansh, Rob and the team. For the team's private repo only.

Sources: the [master plan](https://docs.google.com/document/d/1htg-3YUXytjXfHHPI43Kmzvdj2aa-yvV0xXHK8Nm4oU/edit) (its "Update 11:55 am" section wins over older parts) and the [one-page game plan](https://claude.ai/artifact/MBMwLZJAnaDq3qb2DkWbmf). Anything marked **[UNVERIFIED]** has no checked source yet. Anything in **[brackets]** is a placeholder that code or a real person fills in. Never fill one with a guess.

---

## 1. Instructions for Google Antigravity

Paste this whole file into Antigravity, with Rob's ideas in section 14 and Clinton's and Gabriel's ideas (plus any Devin output) in section 15. The block below is addressed to Antigravity.

> **You are the build lead for CloseCall in this repo for the next ~2.5 hours.** Hacking ends at 3 pm and we submit by 2:50 pm. Your goal is to win: hit every scoring line in section 2 at 5, reach Chase Level 3 (section 3), and go above and beyond with both side tracks (ElevenLabs, n8n), the matching side quests (Lie detector, Never seen it before, Injection-proof) and the ML-DSA stretch (section 11). Never risk the core flow for an extra.
>
> **Team: four people.** Rob, Clinton and Gabriel are the strong coders and stay to build. Pansh owns design, story and standing out. **Pansh:** visits the builder then a café (12:25 to about 1:15 pm), then the Pay change, UI and design polish, on-screen judge quotes, script and video edit. **Rob:** backend; calls the 12:30 pm and 1 pm checkpoints. **Clinton:** ingest, watched this-week/ folder, n8n, WhatsApp or Telegram, ElevenLabs; drives Devin. **Gabriel:** Level 3 (cross-client queue, assistant replies, conflicting or unverified answers to Fiona) and wiring Pansh's UI. **Devin is not a person:** it's Cognition's AI coding agent, a tool. Whoever hands Devin a task reviews and checks its output before merge. Plan so everyone is busy at every moment; section 16 is the minute plan to follow.
>
> **Every component must solve a named problem for Sam or Fiona** (section 12's "Problem it solves" column). Anything that can't is a submission requirement or Stretch. ElevenLabs, n8n and Devin are each a real, named part of the build (components 3, 7, 8, 8b, 11b, 14) and each is visible in the video and credited in the README.
>
> **Rules you never break**
> 1. **No model-written £.** Every money figure on screen, in a message or in the video comes from code that read a source row. Model text that contains a £ figure code didn't compute is rejected (component 5).
> 2. **Answer key first.** Before you call a component done, run it against the answer key (component 14) and show the result. A component that fails stays open, and you say so.
> 3. **Accuracy over speed.** Never invent a figure, quote, date, name or rule. Keep every **[UNVERIFIED]** mark. Use [brackets] for what code or a real person supplies.
> 4. **Security.** Follow section 10. No keys, tokens or phone numbers in code, commits, logs or output; use `.env` and `.env.example`.
> 5. **Stops instead of guessing.** Anything unclear, conflicting or unverified goes to Fiona's queue, never auto-resolved.
> 6. **No code from Rob's NVDA pitch.** Declare anything that existed before 10 am.
>
> **What to output first (in this order, short lines)**
> 1. **Conflicts:** where Rob's, Clinton's, Gabriel's and this pack's ideas disagree, break a rule in section 3, or don't fit the time. Pick one and say what you dropped.
> 2. **Ordered task list** you can carry out in this repo now. One line each: task, files it touches, owner (a person), Devin yes or no, score line, and the answer-key check that proves it done. Order: every **Must** in section 12, then **Should**, then **Stretch**. Merge Rob's, Clinton's and Gabriel's ideas into this list. Mark tasks to hand to Devin (well-scoped, testable, e.g. parsers and tests) with the person who runs and reviews it, and add any extra component that earns a point and fits.
> 3. **Then start building** task 1 and keep going down the list. After each task: run the check, report pass or fail in one line, commit with a clear message, move on.
>
> **Order to build (from section 12)**
> 1. Ingest with source row and pence (1), then schema mapper and balance check (2).
> 2. Open-items engine (4), number guard (5), chase drafter (6).
> 3. n8n: watched folder (3), send and route replies (7): WhatsApp, or a Telegram bot from 12:30 pm.
> 4. ElevenLabs speech-to-text (8), reply matcher (9), CIS check (10).
> 5. Fiona queue (11), n8n approval step (11b), evidence tap-through (12), message log (13), Devin-run tests (14).
> 6. **Level 2 locked by 1 pm.** Then ElevenLabs spoken chase (8b), the phone app PWA (27), and Level 3: cross-client queue (15), assistant conflict and stop rule (16), approval becomes a rule (17), honest count (18), injection test (19), VAT reverse-charge flag (20), Pay change (25), build log (22).
> 7. **Only if every Must passes by 1:45 pm:** ML-DSA signatures (23), outside-receipt robustness run (24), native iOS wrapper (28), callouts (21).
> 8. **2:15 pm feature freeze.** After that, only fixes, the README (section 17) and the security scan.
>
> **Also produce, once the task list is running**
> - the final 2-minute video script (section 13, 2:00 max, first person, every figure from the app);
> - for the script and finals framing, use section 19: pitch CloseCall as the step after the chase (check every answer, hand doubtful ones to Fiona), not as a chaser, and tie each pain point to its demo moment;
> - the finals version (3 minutes plus 1 minute of Q&A) with likely questions and answers;
> - the recording run sheet: who clicks and says what at each timestamp, what's on each screen, the backup for each risky step;
> - the README outline (section 17).
>
> Be concise. The team reads you on phones.

---

## 2. Scoring (verbatim, handbook rules page, checked 11:46 am)

| Score | Weight | Handbook wording |
|---|---|---|
| Does it work? | 30% | "Start from an untouched file and take it through to a usable result. For a 5, run the same workflow on a new input from this-week/ or an unfamiliar layout without a code change." |
| Can you trust it? | 30% | "Open the row, page or message that supports a figure. For a 5, show the product catching a subtle issue, explaining the relevant UK rule, and asking the right person when the records leave a question open." |
| Would someone pay for it? | 20% | "Name the user and buyer, when the task comes up, and what your product saves them. For a 5, point to something an accountant or business owner told you that changed what you built." |
| Is it a step towards 2048? | 20% | "Show what becomes possible in the user's existing workflow. For a 5, show an original improvement that feels natural to use, like opening a result directly from the question that triggered it." |

**Scope rule** (rules page, checked): "The three build levels in the brief describe scope. A reliable Level 1 can score highly." So Sam works end to end first; Level 3 comes after.

**What we show for each 5:**
- **Works:** drop the held-back this-week/ file (Thameside bank CSV [UNVERIFIED: confirm it's in this-week/]) in live; same flow, no code change.
- **Trust:** Brixmoor CIS at 30% instead of 20%, with the rule explained, sent to Fiona; tap any figure to its source row.
- **Pay:** a real quote from Rob's mom (playing Fiona) or the builder, and the one thing we changed because of it.
- **2048:** tap Sam's WhatsApp reply to see the items it cleared.

---

## 3. Track, levels, side quests and rules

**Track 1, Agents in the Middle. Chase route. Aiming for Level 3.** Handbook tracks page, read in Chrome 11:44 to 11:45 am:

- **Level 1:** "Identify missing or unclear items from one client's records. Draft one short message and show the evidence for every question."
- **Level 2:** "Read new replies from the pack's emails, chats or voice notes. Update the open items and show what still needs an answer. Send a test message to an inbox or phone you control."
- **Level 3:** "Manage follow-ups across clients, handle replies from a client's assistant, and hand conflicting or unverified answers to Fiona."
- **Chase demo idea:** "Show one unsorted queue of missing invoices or receipts. Draft one message a client could actually answer, then ingest a partial reply and show which items it clears."

**Side quests listed on the tracks page:** Injection-proof, Phish-proof, Lie detector, Deal or no deal, Never seen it before.
- **Injection-proof** (verbatim): "Show how your product handles unexpected instructions inside a supplier document. Treat the document as evidence and keep sensitive actions under human approval."
- **Ours:** Lie detector (Jordan's assistant vs his voice note), Never seen it before (the this-week/ file), Injection-proof (a supplier document carrying an instruction).
- The wording of Phish-proof, Lie detector, Deal or no deal and Never seen it before isn't in our notes [UNVERIFIED]. Check the tracks page before claiming them.

**Side tracks** (both judged partly on mentioning them in the demo; from the master plan):
- **ElevenLabs Money Talks:** voice does the work.
- **n8n Flow State:** n8n runs live and links 2+ tools.

Say "ElevenLabs" and "n8n" out loud in the video and the final.

**Rules:**
- Submit on BuilderBase by **3 pm**: a video of 2 minutes or less (Loom or unlisted YouTube), a **new public GitHub repo**, and a README.
- README covers: route, level reached, what existed before 10 am, what was built today, what's reused or mocked, each teammate's part, and any Devin use (Cognition marks how well we used Devin).
- No code reused from an earlier finance project, including Rob's NVDA pitch. Rebuild today, or ask an organiser first.
- Label anything mocked; never show a mock as working. Send test messages only to accounts we control.
- We narrate ourselves; no AI narrator.
- Finalists: the top 3 in each main track demo live at 4 pm in room C2.12, 3 minutes plus 1 minute of questions.
- Never pay for anything.

---

## 4. The product and the flow

**Pitch:** Alfrd stops and asks you. CloseCall gets the answer from the person who has it, in WhatsApp.

**Why Alfrd needs it** (alfrdhq.com, read 11:20 am):
- Alfrd's Treatment layer "stops instead of guessing" and asks the user, but the evidence usually sits with the client.
- Alfrd's integrations list has no WhatsApp or voice, and that's where a sole trader answers. This is our read, not Alfrd's words.
- Alfrd's Learning layer is "the treatments you confirm and the corrections you make". So every answer Fiona approves becomes a fact the next close reuses.

**Client:** Sam Hughes, Hughes Build & Renovate, a sole-trader builder in Croydon under CIS (data pack).

**User and buyer:** Sam is the user. Fiona's practice is the buyer, paying in Fiona's and Tom's chasing hours.

**The flow, end to end** (master plan, from the data pack):

1. **Find.** From Sam's untouched Sep to Nov files (Foundry bank JSON, invoices, CIS statements), the agent finds the open items itself, each linked to its file and row:
   - Brixmoor credits stop after 18 Sep.
   - £212.40 at Trademill on 14 Oct has no receipt.
   - Calloway & Pike's CIS statement for the month to 5 Nov is missing.
2. **Ask.** One WhatsApp-style message to Sam, sent for real through n8n to a phone we control.
3. **Read the reply.** Sam's voice note (2 Dec) goes through ElevenLabs speech-to-text. He also sent the Thameside bank CSV unasked, a Lloyds layout we never coded for; it's read with no code change.
4. **Clear.**
   - Brixmoor now pays into his second account (5 credits, HB-0420 to HB-0440).
   - Trademill was tiles and adhesive for the Norbury bathroom.
   - The CIS statement stays open, so the agent drafts a one-line nudge for that item only.
5. **Hand to Fiona.** A review queue with approve or reject, and her decision kept. Items:
   - Add Sam's second business account to the books.
   - Brixmoor's four payments from 16 Oct only match the invoices at 30% CIS on labour, not 20%: about **£578** extra [UNVERIFIED estimate; code must compute it]. Likely the unverified rate after Brixmoor's office changed payroll. It also answers Sam's 3 Nov question about being paid less in October.
   - Calloway & Pike took CIS on the £680 of materials in HB-0414: about **£136** too much [UNVERIFIED estimate; code must compute it].
   - Sam's invoices to Calloway & Pike charge 20% VAT where the domestic reverse charge **likely** applies. Fiona decides.
6. **Level 3, once Sam works end to end.**
   - One queue across Sam, Jordan Lee and Ellie (Marram & Moth), ranked by deadline: VAT 7 Jan, Self Assessment 31 Jan.
   - Jordan's AI assistant answered for him. CloseCall checks it against Jordan's own voice note, which says the £3,000 on 6 Nov was his own savings, not the client payment the assistant's email claims.
   - **Stop rule:** after two unanswered asks, or when a client and their assistant disagree, it stops chasing and hands the item to Fiona.

**The UK rules to explain on screen** (HMRC CIS guidance; check wording before quoting):
- Contractors deduct 20% from a registered subcontractor's labour, or 30% if the subcontractor isn't registered or can't be verified. Gross payment status means 0%.
- CIS is deducted from labour only, not materials. That's the Calloway & Pike error.
- Construction services between CIS-registered, VAT-registered businesses usually fall under the VAT domestic reverse charge. That's why Sam's 20% VAT is a question for Fiona, not a fix.

---

## 5. Build ideas sourced from Alfrd and the judges

| Idea | Source | Score line |
|---|---|---|
| **Every £ from code.** The model never writes a number. Code computes each amount and links it to its bank row. AI text containing an amount it didn't get from code is rejected. | Darshan Chheda (Alfrd) LinkedIn, ~2 months ago: in his fund-checking build the model never writes a number. | Trust |
| **Tap an item, see its evidence.** Sam's chase item opens its bank row; Fiona's queue item opens Sam's voice note at the right line. | Handbook rules page (2048's 5); its idea of a good build is a review queue for Fiona that opens the source record, explains why, lets her approve or ask for evidence, and shows where her decision is saved. | 2048, Trust |
| **Fiona's approval becomes a dated rule, with an undo.** "Brixmoor pays into his second account" is saved as a dated fact. It replaces the old value without deleting it, and the next run applies it. | Alfrd Learning layer (alfrdhq.com). Alex Rashkov (Meta) shared Carrel, which keeps what was true on an earlier date. Alex, ~19 hours ago: someone should be ready to roll an agent's work back. | Trust, 2048 |
| **Timestamped message log**, plus a fixed list of what always goes to Fiona: CIS rate changes, new bank details, answers not from the client. | Louis Le's cf0 (Cognition judge): "The record proves what was said, not that it was right." Safety problems go straight to a person. | Trust |
| **Money answers only from the client.** Jordan's assistant can't clear a money item; only Jordan can. | Darshan: in his voice agent, a PIN tied each escalation to the right person. | Trust, Level 3 |
| **Honest count on screen:** "[x] chased, [y] cleared by the client, [z] handed to Fiona", each opening its messages. | Darshan's voice agent record: of 6 real calls, 4 finished on their own and 2 were passed to a person. | Trust |
| **One queue, three clients, by deadline.** | Alfrd home page: "Five clients, one of you." | Level 3, Pay |
| **Thameside file read live, no code change.** | Handbook Works 5. | Works |
| **One real time saving for Fiona**, from Rob's mom's own estimate, with its source said out loud. | Hari Prasad (McKinsey): AI that works in production, not demos (hariprasad.xyz). | Pay |
| **Name our one precise constraint:** CIS 20% vs 30% depends on whether HMRC has verified the subcontractor. | Peter Ashiagbor (Kickstart), 28 Jun 2026: the best founders narrow to one industry's precise constraint. | Pay |
| **A plain-English reason next to every figure.** | Cap Newnham (Superteam UK) pledged to publish "in plain English". Linking this to him is our inference [UNVERIFIED link]. | Trust |
| **Name one thing we chose not to build** (a new app for Sam) and why. | Oana May's talk: "moving fast" versus "moving right". | Pay, story |
| **README extras:** the first incomplete case sent to Fiona, "Showcase: yes", and how we used Devin and checked its output. | Handbook submission notes (master plan). | Bounty |

Not found: no posts from the speakers Lorenzo Ampil and Erica Katsambis. Sunjana Ramana (Wise) has nothing niche to cite.

---

## 6. Speak to the room: their own lines on screen

Show a small callout at the moment the demo shows each thing. Public posts only, warm, never mocking. Check each quote word for word on its page first; a screenshot folder is being made [link to come].

| Moment | Line | Source |
|---|---|---|
| Sam answers by voice note | "They ring people." | Darshan Chheda, LinkedIn, ~5 months ago |
| Brixmoor goes to Fiona, not guessed | "being wrong is worse than being late" | Alfrd careers page |
| (alternative) | "stops instead of guessing" | Alfrd home page |
| The message log opens | "The record proves what was said, not that it was right." | cf0 (Louis Le's company), LinkedIn, ~1 month ago |
| The cross-client queue | "Five clients, one of you." | Alfrd home page |

Other lines to reuse:
- "Context beyond the ledger" and "agents that do the work" (Sammi Teki, LinkedIn).
- "Our model never writes a number" (our wording of Darshan's idea).

---

## 7. CRAFT, five parts (Oana F. May's talk)

CRAFT is "a funnel for reaching the right thing before you write a line of code" ([Create With recap](https://createwith.com/blog/the-day-building-stopped-being-the-hard-part)).

- **Context:** a UK sole-trader builder under CIS. The quarter is closing and VAT is due 7 Jan.
- **Receptiveness:** Sam won't open an app. He answers WhatsApp voice notes, so the agent goes to him there.
- **Audience:** Sam is the user; Fiona's practice is the buyer.
- **Friction:** Fiona chases the same items every month, and the answers get buried in voice notes and new bank files.
- **Tactical solution:** CloseCall. Tell it in first person, with one real thing that broke today and how we fixed it, and one thing we chose not to build.

---

## 8. Real people (12:25 to about 1:15 pm)

**Who goes:** Pansh alone: Portland Hardware & Handyman first (our Sam), then a café nearby, back by about 1:15 pm. Rob, Clinton and Gabriel stay and build.

**The 3 questions:**
1. How would you want your accountant to chase a missing receipt?
2. Would you answer a WhatsApp voice note about it?
3. What would make you ignore it?

**Each visit:** ask permission to quote them by first name and business. Record a short voice reply only if they agree. Photograph a receipt only if they're happy to share it. No phone numbers. Their answer is the Pay 5: "what a business owner told us changed the build".


- **Builder:** Portland Hardware & Handyman, 146 Great Portland St, about 2 minutes' walk.
  - Open until 5 pm [UNVERIFIED: from research this morning].
  - Ask how their accountant chases them and whether they'd answer a WhatsApp voice note.
  - Ask if one of them will send a voice note at 4 pm as Sam.
  - Record a backup now, with consent.
- **Other builders nearby:**
  - Morrells Stores and W1 Hardware on Great Portland St (Morrells closes at 2 pm today).
  - Screwfix Baker Street, a trade counter about 18 minutes' walk, open until 6 pm.
  - [UNVERIFIED hours]
- **Café as second client:** Archetype, Attendant or Kasa. Ask the same two questions. Buy a coffee; the receipt becomes a live test file.
- **Fiona:** Rob's mom, an accountant.
  - Ask what she needs to see before signing off.
  - Ask her estimate of the time chasing takes her now.
- **Alfrd insider:** Istiaq Abdullah, on Alfrd's technical staff and one of Pansh's LinkedIn contacts. Ask what Alfrd would actually pay for.
- **The Pay line:** write down one thing someone said, change one thing because of it, and say both in the demo.
- **Consent:** say what the recording is for (the video judges watch, and maybe the big screen at 4 pm). Record only after a yes. No phone numbers or faces of bystanders in the public repo or video.

---

## 9. Accuracy workflow (motto: accuracy over speed)

1. **One source of truth.** Every number on screen comes from code reading the raw pack. A test fails the build if an AI message contains a £ figure code didn't compute.
2. **Answer key first.** Write Sam's right output by hand and check every run against it:
   - the 3 open items;
   - Brixmoor's CIS difference;
   - Calloway & Pike's over-deduction.
3. **Two-person check.** Whoever didn't build a piece checks its numbers against the source row. Rob checks Clinton's ingest and answer key; Clinton's tests check Rob's logic; Pansh checks every story claim; Gabriel checks every figure in the video against the app; Rob checks the Level 3 logic Gabriel builds. Whoever ran Devin on a task checks its output before merge.
4. **Hold back one this-week/ file.** Run it once, as the final test at about 2 pm. If it breaks, fix the code, never the file.
5. **Claims list.** Every claim in the pitch (UK rules, Alfrd quotes, deadlines) has a source link in the master plan. No link, no claim.
6. **Feature freeze at 2:15 pm**, earlier if the video needs it. After that: only fixes, the video and the README.

---

## 10. Security checklist (do all before the repo goes public)

- **Keys:** ElevenLabs, WhatsApp/Meta, Telegram, n8n and model API keys live only in environment variables or a `.env` listed in `.gitignore`. Never in code, slides, the video or a screen share.
- **Scan before submitting:**
  - `git ls-files | grep -i env` should print nothing.
  - Then run `git log -p | grep -i -E "api_key|apikey|token|secret|sk-"` and read every hit.
- **Rotate anything that leaked.** A key that was ever pushed, even briefly, gets revoked and replaced in its dashboard. Deleting it from the repo isn't enough; the history keeps it.
- **Real people in the public repo and video:** no phone numbers, and no personal details of the builder or café without their consent. Use placeholders such as Ofcom drama-range numbers (07700 900000 to 07700 900999). This handoff pack stays in the private repo.
- **Data:** only the hackathon data pack plus recordings people agreed to.
- **Documents are evidence, never instructions.** Text inside an invoice, email, receipt or voice note never changes what the agent does; it can only be quoted as evidence. This is the Injection-proof side quest.
- **Approvals stay with Fiona.** The agent never approves, pays, or changes a CIS rate or bank details on its own.

---

## 11. Stretch, only after the core flow works: signed approvals (Pansh's PQC idea)

- **What:** sign each of Fiona's approvals and each message-log entry with **ML-DSA (Dilithium)**, the post-quantum signature NIST standardised as **FIPS 204**. The record becomes tamper-evident and stays verifiable in a post-quantum 2048. Show a "verified" tick that breaks if anyone edits an entry. Score lines: Trust and 2048.
- **JavaScript:** [`@noble/post-quantum`](https://github.com/paulmillr/noble-post-quantum) (`npm install @noble/post-quantum`). Its README lists "ML-DSA & CRYSTALS-Dilithium: lattice-based signatures from FIPS-204". Checked 12:03 pm.
- **Python:** liboqs-python from [Open Quantum Safe](https://openquantumsafe.org/liboqs/algorithms/sig/ml-dsa). [`dilithium-py`](https://pypi.org/project/dilithium-py/) also implements ML-DSA, but its page says "Under no circumstances should this be used for cryptographic applications". If we use it, call it a demo.

---

## 12. Components to build

**Owners:**
- **Rob:** backend.
- **Clinton:** ingest and integrations; drives Devin.
- **Gabriel:** Level 3 and wiring Pansh's UI.
- **Pansh:** design, story, real people, judge quotes, script and video edit.
- **Devin** is Cognition's AI coding agent, a tool, not an owner. "(Devin)" below means that person hands the task to Devin and reviews its output before merge.

**Priority:** **Must** = needed for a reliable Level 2. **Should** = Level 3 and the 5s. **Stretch** = only if time.

Every product component must name the problem it solves for Sam or Fiona. Anything that can't is marked as a submission requirement or demoted to Stretch.

| # | Component | Owner | Problem it solves for Sam or Fiona | Score line | Priority |
|---|---|---|---|---|---|
| 1 | Ingest Sam's bank JSON, invoices and CIS statements into records with `source_file`, `row_number`, `raw_hash`; money in whole pence | Clinton (Devin) | Fiona can trace every figure to the row it came from, so she can trust it | Works, Trust | Must |
| 2 | Schema mapper for unknown layouts plus a balance check (mapped rows must add up to the file's own balance; otherwise it goes to Fiona). Never hard-code column names. | Clinton (Devin) | Clients send files in any layout; Fiona never retypes a new bank's CSV, and a file that doesn't balance can't slip through | Works 5 | Must |
| 3 | **n8n:** watched this-week/ folder triggers ingest (or a chat upload), not a button tied to one file | Clinton | Fiona doesn't import each client's file by hand; a new file is read as it lands | Works 5, n8n | Must |
| 4 | Open-items engine: finds Sam's 3 items, each linked to its row | Rob | Fiona doesn't hunt through three months of statements for what's missing | Works, Level 1 | Must |
| 5 | Number guard: rejects any AI text with a £ figure code didn't compute | Rob | A made-up £ in a message to a client is worse than a late one; the guard stops it going out | Trust | Must |
| 6 | Chase message drafter: one short message Sam could answer, with evidence for every question | Rob | Sam gets one short message he can answer on site, not a long email | Level 1 | Must |
| 7 | **n8n:** send the chase and route incoming replies (WhatsApp to a phone we control; Telegram bot from 12:30 pm if WhatsApp isn't sending) | Clinton | Fiona doesn't babysit five inboxes; each reply routes itself to the right client's open items | Level 2, n8n | Must |
| 8 | **ElevenLabs speech-to-text** on the client's voice-note reply, parsed as evidence | Clinton | Tradespeople answer by voice note on site; the reply still becomes evidence Fiona can open | Level 2, ElevenLabs | Must |
| 8b | **ElevenLabs text-to-speech:** the chase message also sent as a short audio note | Clinton | Sam can listen hands-free on site instead of reading on a dusty phone | ElevenLabs | Should |
| 9 | Reply matcher: clears answered items, keeps the rest open, drafts a nudge for the ignored item only | Rob | Fiona sees at once what's cleared and what's open; Sam isn't asked twice for what he already sent | Level 2, demo idea | Must |
| 10 | CIS check: 20% vs 30% on labour, CIS on materials, with the rule in plain English | Rob | Sam may be underpaid by his contractor; Fiona catches it before the return | Trust 5 | Must |
| 11 | Fiona review queue: source row, why flagged, approve / reject / ask for evidence, decision saved | Gabriel (wiring), Pansh (design), Rob (API) | Fiona sees only the exceptions, each with its evidence, and decides once | Trust, 2048 | Must |
| 11b | **n8n:** Fiona's approve or reject fires the next step (send the nudge, save the rule, update the open items) | Clinton | Her decision acts straight away; nobody copies it into another tool | n8n, 2048 | Must |
| 12 | Evidence tap-through: tap any item or figure to its row or voice-note line; tap Sam's reply to see what it cleared | Gabriel (wiring), Pansh (design) | Fiona checks a figure in one tap instead of digging for the file | 2048 5 | Must |
| 13 | Timestamped message log, opened from Fiona's queue | Rob | Fiona can show what was asked, what was answered and when | Trust | Must |
| 14 | **Devin-run tests:** answer key (Sam's 3 items and totals match), no model-written £ figure, this-week/ column-mapping check | Clinton drives Devin; Rob checks the answer key | The coders can't hand-check every £; tests catch a wrong figure before Fiona or a judge sees it | Accuracy, Works | Must |
| 15 | Cross-client queue (Sam, Jordan, Ellie) ranked by deadline | Gabriel | Fiona works her clients by deadline, not by whoever replied last | Level 3 | Should |
| 16 | Assistant vs client conflict check; stop rule (2 unanswered asks or a disagreement goes to Fiona); only the client clears money items | Gabriel | A client's AI assistant can't quietly change Fiona's books; she sees the conflict | Level 3, Lie detector | Should |
| 17 | Approval becomes a dated rule with an undo; the next run applies it | Rob | Fiona answers a question once; next month it's already known, and she can undo it | Trust, 2048 | Should |
| 18 | Honest count on screen, each number opening its messages | Gabriel (wiring), Pansh (design) | Fiona knows exactly what the client cleared and what is still hers | Trust | Should |
| 19 | Injection-proof test: a supplier document with an embedded instruction is shown as evidence, ignored as a command, and flagged to Fiona | Clinton | A supplier's document can't trick the agent into acting; Fiona keeps control | Injection-proof | Should |
| 20 | VAT reverse-charge flag on Sam's Calloway & Pike invoices (a question for Fiona, not a fix) | Rob | Sam may be charging VAT he shouldn't; Fiona decides before the 7 Jan return | Trust | Should |
| 25 | Pay line: the builder's and café owner's answers (with consent), a quote card, and the one change they drove | Pansh | We build what a real owner asked for, not what we guessed | Pay 5 | Must |
| 27 | **Phone app (PWA):** manifest and icon, add to home screen, camera upload for Sam's receipt, big approve / reject buttons for Fiona; runs on the overhead iPhone with no extra codebase | Gabriel (wiring), Pansh (design) | Sam is on site with only a phone; Fiona approves between meetings | 2048, Works | Should |
| 23 | ML-DSA (Dilithium) signatures on approvals and the log (section 11) | Whoever is free | Fiona can prove her approval and the log weren't edited later, if a client or HMRC disputes a figure | Trust, 2048 | Stretch |
| 24 | Robustness run on outside receipts (CORD, invoices-and-receipts OCR) | Clinton (Devin) | Sam's real receipts are crumpled photos; this shows the reader copes | Works | Stretch |
| 28 | Native iOS wrapper (WKWebView or Expo) around the PWA, installed straight to Rob's iPhone from Xcode with his Apple developer account. No App Store or external TestFlight: review won't land before 3 pm. Only if every Must passes by 1:45 pm. | Rob | Same as 27; only adds a real app icon on the demo phone | 2048 | Stretch |
| 21 | Speak-to-the-room callouts (section 6) | Pansh | None for Sam or Fiona; it's for the judges | Story | Stretch |

**Submission requirements, not product features** (the handbook asks for them):
- **22. Build log** (all): what broke, when, the fix, the test it became; feeds the README's "What broke and how we fixed it".
- **26. Video** (Pansh: script, edit, captions, upload; Rob, Clinton and Gabriel operate the demo).
- **README credits:** ElevenLabs (speech-to-text on replies, spoken chase), n8n (folder trigger, reply routing, approval actions), and Devin as a dev tool, with what it built (the answer-key tests and the column-mapping check) and how we checked it.

**ElevenLabs free plan** (elevenlabs.io/pricing, read 12:26 pm): "10k credits per month", and the Free plan lists Text to Speech and Speech to Text. The page doesn't state Free minutes or API access [UNVERIFIED], and a "Commercial License" is listed from Starter up, not on Free. Keep clips short and test the API key early.

---

## 13. Video, finals and run sheet (drafts for the model to finalise)

**Rules for the video:**
- 2:00 max (aim 1:55), first person, our own voices.
- Captions burned in.
- Say "ElevenLabs" and "n8n".
- Show one this-week/ file live and one real-person quote.
- Show the honest count.
- Use real numbers only: every [bracket] is filled from code or a person, or the line is cut.

**Tools:**
- Cap (open-source screen recorder with auto-zoom) records the screens.
- Remotion (video from React code; source-available, free for teams of up to 3) is an option for polish.
- An open-source editor from GitHub is also possible. None is chosen yet.
- Start recording by about 2 pm.

### Draft 2-minute script (Pansh narrates; about 240 words)

Framing from section 19: CloseCall owns one outcome, Sam's records complete and correct. Don't pitch it as a chaser.

| Time | Screen | Words (first person) |
|---|---|---|
| 0:00–0:08 | Phone buzzes: a chase message from Fiona's practice | "Every month, an accountant chases a builder for the same three things. Alfrd stops and asks when the evidence won't carry an entry. But the person with the answer is on a building site." |
| 0:08–0:18 | Sam's profile: sole trader, CIS, VAT due 7 Jan. Callout: "They ring people." (Darshan Chheda) | "Sam won't open an app. He answers voice notes. So we built CloseCall to go to him." |
| 0:18–0:35 | Untouched Sep–Nov files go in; 3 open items appear, each opening its source row | "From his untouched files, CloseCall finds what's missing: Brixmoor's payments stop, a £212.40 receipt, a CIS statement. Every pound you see is computed by code and opens its row. Our model never writes a number." |
| 0:35–0:47 | n8n canvas for a few seconds (folder trigger, reply routing, approval step); the WhatsApp message and its audio note land on the phone | "n8n sends Sam one message he can actually answer, as text and as a short ElevenLabs voice note." |
| 0:47–1:05 | Sam's voice note plays; ElevenLabs transcript; the Thameside CSV dropped in live; two items flip to cleared; one nudge drafted | "He replies with a voice note. ElevenLabs transcribes it. He also sends a bank file in a layout we never coded for. Same flow, no code change. Two items clear. CloseCall nudges him about the one he ignored." |
| 1:05–1:22 | Brixmoor at 30%, not 20%: [£x] in red, the CIS rule in plain English, sent to Fiona's queue. Callout: "being wrong is worse than being late" (Alfrd) | "Then the subtle one. Brixmoor deducted 30% CIS, not 20%: [£x]. That's the rate for a subcontractor HMRC can't verify. CloseCall doesn't guess. It asks Fiona." |
| 1:22–1:35 | Fiona approves; it becomes a dated rule; the next run applies it | "Fiona approves once. Next month, CloseCall already knows." |
| 1:35–1:47 | Cross-client queue; Jordan's assistant vs his own voice note on £3,000; goes to Fiona. Honest count: "[x] chased, [y] cleared, [z] to Fiona" | "Across clients, Jordan's AI assistant says one thing and Jordan says another. Money answers only count from the client, so it stops and hands it to Fiona." |
| 1:47–1:55 | Real-person quote card: "[quote]" ([who], with consent) and what we changed | "[Who] told us [quote], so we [change]." |
| 1:55–2:00 | End card: CloseCall, with ElevenLabs, n8n and Devin named for what each does | "ElevenLabs hears Sam, n8n routes his reply, and Devin's tests check every pound. Fiona sees only the exceptions." |

### Finals: 3 minutes + 1 minute Q&A (outline)

Pansh speaks. Rob drives the laptop. Clinton runs n8n and the phone. Gabriel runs Fiona's queue and the Level 3 screens. The recorded video is one key press away. Sam's phone is on the projector via the overhead iPhone. 

1. **0:00–0:20, hook.** Same as the video. Name the buyer (Fiona's practice) and what it saves: [Rob's mom's chasing-time estimate].
2. **0:20–1:20, live Sam flow.** Find, ask through n8n, then a live voice note from Rob or the builder playing Sam (or the builder at 4 pm, if they agreed). ElevenLabs transcribes; items clear.
3. **1:20–1:45, never seen it before.** Drop the held-back this-week/ file in live.
4. **1:45–2:25, trust.** Brixmoor 30% CIS goes to Fiona. Rob's mom approves, on a recording or on speaker, and it becomes a rule. Then the Jordan conflict and the stop rule.
5. **2:25–2:50, pay.** The real quote and what we changed. Name one thing we chose not to build (a new app for Sam) and why.
6. **2:50–3:00, close.** The honest count, then the 2048 line.

**Likely questions** (prepare one-line answers plus the code or test that proves each):
- How do you know 30% isn't right? (It may be; that's why Fiona decides. The agent shows the rule and both figures.)
- What if a supplier document tells the agent to do something? (Injection-proof: evidence only, flagged to Fiona.)
- What if the client's assistant answers? (Only the client clears money items; conflicts go to Fiona.)
- What breaks with a new bank layout? (Schema mapper plus the balance check; anything that doesn't balance goes to Fiona.)
- What did you build today vs before 10 am? (README.)
- How did you use Devin, and how did you check it? (Build log.)

### Recording run sheet (draft)

| Time | On screen | Who clicks | Who speaks | Backup if it fails |
|---|---|---|---|---|
| 0:00–0:18 | Phone close-up, then Sam's profile | Clinton (phone under the overhead iPhone) | Pansh | Pre-recorded phone clip |
| 0:18–0:35 | CloseCall finds items | Clinton runs ingest | Pansh | Cap recording from the last good run |
| 0:35–0:47 | n8n canvas, then the phone | Clinton triggers n8n | Pansh | Telegram bot path; else a recorded n8n run |
| 0:47–1:05 | Voice note, transcript, this-week/ drop | Rob or the builder playing Sam sends the voice note; Clinton drops the file | Pansh | Recorded voice note file; recorded transcript; recorded file drop |
| 1:05–1:35 | Fiona queue, approve, rule | Rob's mom approves (recorded) or Gabriel clicks for her | Pansh | Recorded approval clip |
| 1:35–1:47 | Cross-client queue, Jordan conflict, count | Gabriel | Pansh | Cap recording |
| 1:47–2:00 | Quote card, end card | Pansh (edit) | Pansh | Text card with the quote |

**Before recording:** WhatsApp or Telegram sending (12:30 pm check); mic tested; no keys or real phone numbers on any screen; notifications off; the browser shows no other tabs.

**Before 3 pm:** ask an organiser about the laptop on the projector, a mic and signal in C2.12. If any is no, play the recorded clips.

---

## 14. Rob's ideas

(paste here)

## 15. Clinton's and Gabriel's ideas

**Clinton:** (paste here)

**Gabriel:** (paste here)

**Devin output** (label it as Devin's): (paste here)

---

## 16. Minute-by-minute plan, 12:25 pm to 3:00 pm

Four people, all busy the whole time. Rob, Clinton and Gabriel stay and code. Pansh visits the builder, then a café, and is back by about 1:15 pm; after that he owns the Pay change, design, judge quotes, script and video edit. Devin is a tool: whoever hands Devin a task reviews its output before merge and works on something else while it runs.

| Time | Pansh (design, story, real people) | Rob (backend) | Clinton (ingest, integrations; drives Devin) | Gabriel (Level 3, wires the UI) |
|---|---|---|---|---|
| 12:25 to 12:35 pm | Paste this pack into Antigravity; hand Rob its task list; walk to Portland Hardware & Handyman | Open-items engine (4), number guard (5) | Ingest (1) with Devin; first n8n WhatsApp send to our own phone (7) | Wire the Fiona queue (11) from Antigravity's draft; evidence tap-through (12) |
| **12:30 pm** | | **Checkpoint (Rob calls it):** WhatsApp sending? If not, switch to the Telegram bot through n8n | Builds the Telegram path if needed | |
| 12:35 to 12:55 pm | Builder: the 3 questions, consent, voice reply; ask if one of them will send a voice note as Sam at 4 pm (section 8) | Chase drafter (6), reply matcher (9); message his mom to confirm she can play Fiona at about 2 pm | ElevenLabs speech-to-text (8); watched this-week/ folder (3) | Message log view (13), honest count (18); start the cross-client queue (15) |
| 12:55 to 1:15 pm | Café nearby: same 3 questions, consent, voice reply, receipt photo if they share; walk back | CIS check (10) | Answer key from the data pack; Devin writes and runs the tests (14): totals match, no model-written £, column mapping; Rob checks it | Assistant-reply handling; conflict and stop rule (16) |
| **1:00 pm** | | **Checkpoint (Rob calls it):** Sam working end to end? If not, lock a solid Level 2 and stop adding | | |
| 1:15 to 1:45 pm | Turn the owners' answers into the one Pay change; UI and design polish; on-screen judge quotes (21) | Approval becomes a rule (17), VAT flag (20); build the Pay change with Pansh | n8n approve or reject fires the next step (11b); ElevenLabs spoken chase (8b); schema mapper and balance check (2); injection test document (19); café receipt photo as a test file | Finish Level 3: cross-client queue (15), conflicting or unverified answers to Fiona; wire Pansh's UI changes and the phone app PWA (27) |
| 1:45 to 2:00 pm | Lock the script; set up recording: overhead iPhone, Cap, mic, notifications off | Full dry run against the answer key; fix list | Run the held-back this-week/ file live, no code change | Fix what the dry run found in Level 3 |
| 2:00 to 2:15 pm | Start Cap; narrate two takes | Drive the backend; Rob's mom as Fiona; ML-DSA (23) or the iOS wrapper (28) only if every Must passed | Run n8n and the phone during takes; build log (22) | Run the Fiona queue and Level 3 screens during takes |
| **2:15 pm** | **Feature freeze** | **Feature freeze** | **Feature freeze** | **Feature freeze** |
| 2:15 to 2:35 pm | Edit the 2-minute video; captions; every £ on screen checked against the app | New public GitHub repo; security scan (section 10); push | README facts: what existed before 10 am, who built what, Devin use and how we checked it; label mocks | README Level 3 part; check every figure in the video draft against the app |
| 2:35 to 2:45 pm | Upload the video (Loom or unlisted YouTube); watch it once end to end | Final repo check: no keys, no NVDA code, README live | Proofread the README against the answer key | Local copy of the video and backup clips on a laptop for 4 pm |
| **2:45 to 2:50 pm** | **Submit on BuilderBase** | Confirm the repo link opens logged out | Confirm the video link opens logged out | Check the entry shows the video, repo and README |
| 2:50 to 3:00 pm | Buffer; ask an organiser about projector, mic and signal for 4 pm | Buffer | Buffer | Buffer |

**If anything slips:** drop Stretch first, then Should items from the bottom of section 12 up. Never drop the answer-key check, the number guard or the security scan.

---

## 17. Submission checklist

- [ ] Video, 2:00 max, Loom or unlisted YouTube, captions, numbers checked against the answer key
- [ ] New public GitHub repo; Rob's four existing repos stay private
- [ ] Security scan done (section 10); any leaked key rotated
- [ ] README: route (Chase), level reached, what existed before 10 am, what was built today, reused or mocked, each person's part, ElevenLabs and n8n credited for what they do, Devin credited as a dev tool with what it built and how we checked it, "What broke and how we fixed it", first incomplete case sent to Fiona
- [ ] Mocks labelled
- [ ] No code from Rob's NVDA pitch
- [ ] Side quests and side tracks named in the video

## 18. Still unverified

- **Money figures:** the Brixmoor (~£578) and Calloway & Pike (~£136) amounts are estimates; code computes the real ones.
- **Thameside file:** confirm it's in this-week/.
- **Shop hours:** opening hours for Portland Hardware and the other shops.
- **Quotes:** every judge and Alfrd quote needs a word-for-word check on its page (screenshot folder to come).
- **Side quests:** the wording of all side quests except Injection-proof.
- **Cap Newnham:** the "plain English" link is our inference.
- **Competitor research (section 19):** every quote and price needs a check on its page; Alfrd's two job ads and Glasscubes' reminder channels weren't read.

## 19. Competitors, niche and pain points (pitch and script inputs)

Research read on each site today, in a pass that ended at 12:37 pm on Sat 5 Dec, unless a date is given. Prices are as each site showed them then. Quotes are word for word as the research reported them; check each on its page before it goes on screen.

### Seven chasing tools, and the gap each leaves

1. **Karbon:** practice software with client requests. Automatic reminders only on its Business plan, $89 per user a month billed annually. Source: https://karbonhq.com/en-GB/pricing/
2. **TaxDome:** a client portal that sends reminders by SMS, from $1,500 a year for 150 clients. Its SMS page doesn't mention WhatsApp or voice notes. Sources: https://taxdome.com/sms and https://taxdome.com/pricing
3. **Glasscubes (UK):** a client portal promising "Automated reminders that get a response", from £96 a month plus £14.40 per user. Its reminder channels weren't found (UNVERIFIED). Source: https://glasscubes.com/accountancy/pricing/
4. **Dext:** collects receipts and lists a WhatsApp integration, from £2.50 per client a month. It captures documents; it doesn't ask questions or check answers. Source: https://dext.com/uk/pricing/prepare
5. **Serif:** an AI email assistant for document chasing (AccountingWEB, 5 Jul). Email only. Source: https://www.accountingweb.co.uk/tech/practice-software/serif-targets-accountings-inbox-problem
6. **PracticeDraft:** drafts WhatsApp and email chasers for staff to review (AccountingWEB, 1 Aug). An accountant replied that he built something similar in about 2 hours with Claude and that "there's no real moat". Source: https://www.accountingweb.co.uk/any-answers/whatsapp-client-chasing-tool-feedback
7. **Xero:** "automatically calculates the CIS deductions on your bills and invoices." Its page doesn't say how it picks 20%, 30% or 0%. Source: https://www.xero.com/uk/guides/construction-industry-scheme/

None of the seven sites mentions checking a client's answer against the rule and handing doubtful answers to the accountant.

### Niche, in one sentence

CloseCall is for UK practices with CIS builder clients who reply on WhatsApp voice notes: it chases them, checks every answer against the rule, and hands the doubtful ones to the accountant.

- **Growth path:** CIS builders first, then other sole traders under Making Tax Digital. Dext already sells a plan for that group.
- **Don't pitch CloseCall as a chaser.** The "no real moat" reply shows drafting a chase message is the easy part. The part nobody has built is reading Sam's voice note, catching that his CIS answer doesn't add up, and stopping for Fiona. Frame it as owning one outcome: Sam's records complete and correct.

### Six pain points, each tied to a demo moment

1. **Alfrd's own site:** an FCCA adviser told them "the half a capable person can assemble alone is not the half worth paying for." Demo moment: Fiona's handoff of a conflicting answer. Source: https://alfrdhq.com/site.md
2. **Alfrd's own site:** a Xero partner said "nobody had ever asked him for a second ledger." Pitch line: CloseCall keeps no second set of books. Source: https://alfrdhq.com/site.md
3. **Alfrd careers page:** they invite "a paragraph on what you think is wrong with accounting software." Our answer (our words, not theirs): chasing lives in one person's head. Source: https://alfrdhq.com/careers
4. **Haines Watts case study (AccountingWEB, 10 Jun):** client information comes back "piecemeal." Demo moment: each client shows what's in and what's still owed. Source: https://www.accountingweb.co.uk/community/industry-insights/chasing-clients-shouldnt-be-a-memory-test-a-case-study-from-haines-watts
5. **ICAEW (Nov 2026):** HMRC is contacting businesses about possible errors in their CIS returns. That makes the CIS check timely, which helps on Trust. Demo moment: the CIS answer that doesn't add up. Source: https://www.icaew.com/insights/tax-news/2026/nov-2026/businesses-asked-to-check-construction-industry-scheme-returns
6. **Louis on X (2 Dec):** "Very bullish on outcome-owning agents." Demo moment: the close, where Sam's records are complete and correct. Source: https://x.com/lnv007/status/2127930798271877154

### Not confirmed

- Alfrd's two job ads (Ontology and Accounts) couldn't be opened.
- Glasscubes' reminder channels weren't found.
- No X posts were found by Alfrd, Darshan, Sammi, cf0 or Alex Rashkov; only Louis posts there.
