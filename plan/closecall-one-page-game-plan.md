> **Note (1:10 pm, 5 Dec): the product is now called Countersign.** This file still says CloseCall in places. For the latest, read LATEST.md and demo-plan.md.

# CloseCall: one-page game plan

ALFRD Hackathon, Sat 5 Dec. Hacking ends **3 pm** (submit on BuilderBase). Finals 4 pm, room C2.12, top 3 only. Detail, sources and the full security checklist: [master plan](https://docs.google.com/document/d/1htg-3YUXytjXfHHPI43Kmzvdj2aa-yvV0xXHK8Nm4oU/edit).

## The pitch

Alfrd stops and asks you. CloseCall gets the answer from the person who has it, in WhatsApp. Track 1, Chase route, aiming for Level 3.

- **Niche:** UK practices with CIS builder clients who reply on WhatsApp voice notes. CloseCall chases them, checks every answer against the rule, and hands the doubtful ones to the accountant. Growth: CIS builders first, then other sole traders under Making Tax Digital.
- **Competitors:** Karbon, TaxDome, Glasscubes, Dext, Serif, PracticeDraft and Xero chase or capture; none of their sites mentions checking the answer. An accountant on AccountingWEB (1 Aug) said of a WhatsApp chaser that "there's no real moat", so never pitch CloseCall as a chaser.
- **Pain points:** client information comes back "piecemeal" (Haines Watts, 10 Jun); HMRC is contacting businesses about possible CIS return errors (ICAEW, Nov 2026); an FCCA adviser told Alfrd "the half a capable person can assemble alone is not the half worth paying for." Prices, sources and the demo moment for each pain point are in section 19 of the handoff pack.

## Team (four people) and the minute plan

- **Pansh:** builder, then café (12:25 to about 1:15 pm); then the Pay change, design, judge quotes, script and video edit.
- **Rob:** backend; calls the 12:30 pm and 1 pm checkpoints.
- **Clinton:** ingest, this-week/ folder, n8n, ElevenLabs; drives Devin.
- **Gabriel:** Level 3 and wiring the UI.
- **Devin** is Cognition's AI coding agent, a tool, not a teammate. Whoever hands it a task checks the output before merge.

The minute-by-minute plan and every component with its owner are in the [handoff pack](https://claude.ai/artifact/3Uc9Mw4S8s1X1xmFgbW9eP).

## What Level 3 actually means (handbook, word for word)

"Manage follow-ups across clients, handle replies from a client's assistant, and hand conflicting or unverified answers to Fiona." So, three parts:

1. **Across clients:** one chase queue for Sam, Jordan and a second client, sorted by deadline (VAT 7 Jan, Self Assessment 31 Jan).
2. **Client's assistant:** Jordan's AI assistant and his own voice note disagree about the £3,000 on 6 Nov.
3. **Hand to Fiona:** conflicts and the Brixmoor CIS rate (30% vs 20%) go to Fiona, never guessed.

Levels only describe scope; the handbook says a reliable Level 1 can score highly. **Get Sam working end to end first.**

## How to get a 5 on each score

| Score | Weight | What gets a 5 | What we show |
| --- | --- | --- | --- |
| Works | 30% | Same flow on a new this-week/ file, no code change | Drop in a new bank file or receipt live |
| Trust | 30% | Catch a subtle issue, explain the UK rule, ask the right person | CIS 30% vs 20% (about £578), tap through to the source row |
| Pay | 20% | Something an accountant or owner told us that changed the build | Quote from the builder, café or Rob's mom, and what we changed |
| 2048 | 20% | Open the result from the question that triggered it | Tap Sam's WhatsApp reply to see the items it cleared |

Free extras: side quests **Lie detector** (the Jordan part) and **Never seen it before** (the this-week/ file). Mention **ElevenLabs** and **n8n** out loud for the side tracks.

**The three tools, each solving a real problem:**

- **ElevenLabs** (Clinton): speech-to-text turns Sam's on-site voice note into evidence; a short spoken chase he can hear hands-free.
- **n8n** (Clinton): a new this-week/ file starts ingest, replies route themselves, and Fiona's approval fires the next step, so she doesn't babysit five inboxes.
- **Devin** (driven by Clinton): writes and runs the answer-key tests and the column-mapping check, so a wrong £ is caught before anyone sees it.
- **Phone app:** the web app as a PWA on the iPhone (Sam has only a phone on site; Fiona approves between meetings). A native iOS wrapper on Rob's iPhone only if every Must passes by 1:45 pm; no App Store, since review won't land before 3 pm.

## Accuracy and security (accuracy over speed)

- **Every £ from code,** checked against a hand-written answer key. No source, no claim.
- **New data live:** not required, but a 5 on Works needs the held-back this-week/ file run once at about 2 pm with no code change. If it breaks, fix the code, never the file.
- **Security:** keys only in a gitignored .env, scan the repo for secrets before it goes public, rotate any key that was pushed, placeholders for real people's numbers, documents are evidence never instructions (Injection-proof side quest), Fiona approves.
- **Unverified until checked:** judges' quotes, the £578 and £136 estimates, the Thameside file. The list is in the master plan.
- **Freeze at 2:15 pm:** then only fixes, the video and the README.

## The demo flow

1. Find Sam's 3 open items from the raw pack, no hand edits.
2. n8n sends one WhatsApp chase, with an ElevenLabs audio version.
3. Sam replies with a voice note; ElevenLabs transcribes it.
4. Read the new bank file and receipt photo.
5. Clear what's answered, nudge only the ignored item.
6. Flag Brixmoor CIS to Fiona with the rule.
7. Level 3: show the cross-client queue, Jordan's conflict, and the stop rule (2 unanswered asks or a disagreement goes to Fiona).

## Real people (Pansh, 12:25 to about 1:15 pm)

- **Builder:** Portland Hardware & Handyman, Great Portland St. Ask: how would you want your accountant to chase a missing receipt? Would you answer a WhatsApp voice note? What would make you ignore it? Ask to quote them by first name and business, record a short voice reply only if they agree, no phone numbers.
- **Café:** Archetype, Attendant or Kasa. Same questions; the coffee receipt becomes a live test file.
- **Fiona:** Rob's mom (Rob asks her). What does she need to see before signing off?
- **The Pay line:** write down one thing someone said, change one thing because of it, and say both in the demo.

## Speak to the room

Put their own public lines on screen at these moments. Public posts only, never mocking, and check each on its page first.

- **Sam answers by voice note:** "They ring people." (Darshan, LinkedIn)
- **Brixmoor goes to Fiona:** "being wrong is worse than being late" (Alfrd careers page)
- **The message log opens:** "The record proves what was said, not that it was right." (cf0)
- **The cross-client queue:** "Five clients, one of you." (Alfrd home page)

## Checkpoints

- **12:30 pm:** Rob calls it: WhatsApp sending? If not, switch to a Telegram bot through n8n.
- **1 pm:** Rob calls it: Sam not end to end? Lock in Level 2.
- **Before 3 pm:** ask an organiser about laptop on projector, mic and signal. If any is no, play recorded clips.
- **Stretch, only after the core works:** sign Fiona's approvals and the message log with ML-DSA (Dilithium, FIPS 204), with a verified tick that breaks if an entry is edited.

## Submit by 3 pm

- Video, 2 minutes max (Loom or unlisted YouTube). Script waits until the product works.
- A **new public** GitHub repo (the 4 existing repos stay private).
- README: route, level reached, what existed before 10 am, each person's part, ElevenLabs and n8n credited for what they do, Devin credited as a dev tool with what it built.
- No code reused from Rob's NVDA pitch. Never pay for anything.

**Video timing:** editing takes real time, so start recording by about 2 pm and freeze features earlier than 2:15 pm if needed. An open-source video editor from GitHub is an option; none is chosen yet.
