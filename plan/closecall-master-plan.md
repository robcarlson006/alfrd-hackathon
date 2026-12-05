> **Note (1:10 pm, 5 Dec): the product is now called Countersign.** This file still says CloseCall in places. For the latest, read LATEST.md and demo-plan.md.

# ALFRD master plan (Quick read + full plan)

# Quick read: CloseCall at ALFRD
One page for the team: Pansh, Rob, Clinton and Gabriel. The full plan follows after this page.
**Subject to change.** This plan is a starting point. We’ll upload it to Claude during the hackathon and update it once the brief and Alfrd’s data are out at 10 am.
## Update 11:55 am, Sat 5 Dec: everything decided since the 10 am plan
### Update 12:30 pm: team, tools and phone app
This replaces the roles, the Devin lines and the real-people timing anywhere below. The older "who does what" sections further down are history; where they differ, this wins. The minute-by-minute plan to 3 pm is section 16 of the handoff pack (phone copy: https://claude.ai/artifact/3Uc9Mw4S8s1X1xmFgbW9eP).
Team, four people. Pansh: design, the story and standing out; visits Portland Hardware & Handyman, then a café nearby, alone, back about 1:15 pm; then the Pay change, UI polish, on-screen judge quotes, script and video edit. Rob: backend; calls the 12:30 pm and 1 pm checkpoints; asks his mom to play Fiona. Clinton: ingest, the watched this-week/ folder, n8n, WhatsApp or Telegram and ElevenLabs; drives Devin. Gabriel: Level 3 (the cross-client queue, replies from a client's assistant, conflicting or unverified answers to Fiona) and wiring Pansh's UI.
Devin is Cognition's AI agent, a tool and not a teammate. Whoever hands Devin a task reviews its output before merge.
The three tools, each solving a real problem. ElevenLabs: Sam hears the chase as a short voice note and his spoken reply is transcribed, so he can answer from site without typing. n8n: routes each reply to the right client and open item, so Fiona never sorts messages by hand. Devin: Clinton has it write and run the tests that check every pound against the answer key, so no wrong figure reaches Fiona. All three are Musts, shown in the video and credited in the README.
Every component names the problem it solves for Sam or Fiona. Anything that can't is cut or moved to Stretch.
Phone app: a PWA is a Should. A native iOS wrapper on Rob's iPhone through Xcode is a Stretch, only if every Must passes by 1:45 pm. No App Store or external TestFlight.
Real-people questions: How would you want your accountant to chase a missing receipt? Would you answer a WhatsApp voice note? What would make you ignore it? Ask consent to quote by first name and business, record a voice reply only with consent, photograph a receipt only if shared, and take no phone numbers.
### Competitors, niche and pain points (pitch and script inputs)
From the research pass that ended at 12:37 pm. Each site was read today unless a date is given; prices are as the sites showed them then. Quotes are word for word as the research reported them; check each on its page before it goes on screen.
Competitor 1, Karbon: practice software with client requests. Automatic reminders only on its Business plan, $89 per user a month billed annually. https://karbonhq.com/en-GB/pricing/
Competitor 2, TaxDome: a client portal that sends reminders by SMS, from $1,500 a year for 150 clients. Its SMS page doesn't mention WhatsApp or voice notes. https://taxdome.com/sms and https://taxdome.com/pricing
Competitor 3, Glasscubes (UK): a client portal promising "Automated reminders that get a response", from £96 a month plus £14.40 per user. Its reminder channels weren't found [UNVERIFIED]. https://glasscubes.com/accountancy/pricing/
Competitor 4, Dext: collects receipts and lists a WhatsApp integration, from £2.50 per client a month. It captures documents; it doesn't ask questions or check answers. https://dext.com/uk/pricing/prepare
Competitor 5, Serif: an AI email assistant for document chasing (AccountingWEB, 5 Jul). Email only. https://www.accountingweb.co.uk/tech/practice-software/serif-targets-accountings-inbox-problem
Competitor 6, PracticeDraft: drafts WhatsApp and email chasers for staff to review (AccountingWEB, 1 Aug). An accountant replied that he built something similar in about 2 hours with Claude and that "there's no real moat". https://www.accountingweb.co.uk/any-answers/whatsapp-client-chasing-tool-feedback
Competitor 7, Xero: "automatically calculates the CIS deductions on your bills and invoices." Its page doesn't say how it picks 20%, 30% or 0%. https://www.xero.com/uk/guides/construction-industry-scheme/
Gap: none of the seven sites mentions checking a client's answer against the rule and handing doubtful answers to the accountant.
Niche, in one sentence: CloseCall is for UK practices with CIS builder clients who reply on WhatsApp voice notes: it chases them, checks every answer against the rule, and hands the doubtful ones to the accountant.
Growth path: CIS builders first, then other sole traders under Making Tax Digital. Dext already sells a plan for that group.
No real moat in chasing: don't pitch CloseCall as a chaser. Drafting the message is the easy part. The part nobody has built is reading Sam's voice note, catching that his CIS answer doesn't add up, and stopping for Fiona. Frame it as owning one outcome: Sam's records complete and correct.
Pain point 1, Alfrd's own site: an FCCA adviser told them "the half a capable person can assemble alone is not the half worth paying for." Demo moment: Fiona's handoff of a conflicting answer. https://alfrdhq.com/site.md
Pain point 2, Alfrd's own site: a Xero partner said "nobody had ever asked him for a second ledger." Pitch line: CloseCall keeps no second set of books. https://alfrdhq.com/site.md
Pain point 3, Alfrd careers page: they invite "a paragraph on what you think is wrong with accounting software." Our answer (our words, not theirs): chasing lives in one person's head. https://alfrdhq.com/careers
Pain point 4, Haines Watts case study (AccountingWEB, 10 Jun): client information comes back "piecemeal." Demo moment: each client shows what's in and what's still owed. https://www.accountingweb.co.uk/community/industry-insights/chasing-clients-shouldnt-be-a-memory-test-a-case-study-from-haines-watts
Pain point 5, ICAEW (Nov 2026): HMRC is contacting businesses about possible errors in their CIS returns, which makes the CIS check timely and helps on Trust. Demo moment: the CIS answer that doesn't add up. https://www.icaew.com/insights/tax-news/2026/nov-2026/businesses-asked-to-check-construction-industry-scheme-returns
Pain point 6, Louis on X (2 Dec): "Very bullish on outcome-owning agents." Demo moment: the close, where Sam's records are complete and correct. https://x.com/lnv007/status/2127930798271877154
Not confirmed: Alfrd's two job ads (Ontology and Accounts) couldn't be opened; Glasscubes' reminder channels weren't found; no X posts were found by Alfrd, Darshan, Sammi, cf0 or Alex Rashkov (only Louis posts there).
### Decided between 11:30 am and noon
This section holds what the team settled between 11:30 am and noon. Where it differs from the plan below, this section wins. The quick version is the [CloseCall: one-page game plan](https://claude.ai/artifact/MBMwLZJAnaDq3qb2DkWbmf).
**Motto: accuracy over speed.** Every figure and claim in the build and the pitch has a source.
### Chase Level 3 and the scope rule
- **Level 1, handbook wording:** "Identify missing or unclear items from one client's records. Draft one short message and show the evidence for every question."
- **Level 2, handbook wording:** "Read new replies from the pack's emails, chats or voice notes. Update the open items and show what still needs an answer. Send a test message to an inbox or phone you control."
- **Chase demo idea, handbook wording:** "Show one unsorted queue of missing invoices or receipts. Draft one message a client could actually answer, then ingest a partial reply and show which items it clears."
- **Source:** the handbook tracks page, read in Chrome at 11:44 am (the page only loads in a browser). Level 3 is below.
- **Level 3, handbook wording:** "Manage follow-ups across clients, handle replies from a client's assistant, and hand conflicting or unverified answers to Fiona." Level 3 is three parts, not only "all clients".
- **Across clients:** one chase queue for Sam, Jordan and a second client, sorted by deadline (VAT 7 Jan, Self Assessment 31 Jan).
- **Client's assistant:** Jordan's AI assistant and his own voice note disagree about the £3,000 on 6 Nov.
- **Hand to Fiona:** that conflict and the Brixmoor CIS rate (30% vs 20%, about £578) go to Fiona, never guessed.
- **Scope rule (**[**rules page**](https://alfrd-hack.vercel.app/handbook/rules)**):** "The three build levels in the brief describe scope. A reliable Level 1 can score highly." So Sam works end to end first, and Level 3 comes after.
### Scoring: what earns a 5
- **Works (30%):** the same flow runs on a new file from this-week/ with no code change.
- **Trust (30%):** catch a subtle issue (the CIS 30% vs 20%), explain the UK rule and ask the right person.
- **Would someone pay (20%):** "point to something an accountant or business owner told you that changed what you built."
- **Step towards 2048 (20%):** open the result straight from the question that triggered it, for example tapping Sam's WhatsApp reply to see what it cleared.
- **Handbook wording, checked on the rules page at about 11:46 am:**
- **Does it work? 30%** Start from an untouched file and take it through to a usable result. For a 5, run the same workflow on a new input from this-week/ or an unfamiliar layout without a code change.
- **Can you trust it? 30%** Open the row, page or message that supports a figure. For a 5, show the product catching a subtle issue, explaining the relevant UK rule, and asking the right person when the records leave a question open.
- **Would someone pay for it? 20%** Name the user and buyer, when the task comes up, and what your product saves them. For a 5, point to something an accountant or business owner told you that changed what you built.
- **Is it a step towards 2048? 20%** Show what becomes possible in the user's existing workflow. For a 5, show an original improvement that feels natural to use, like opening a result directly from the question that triggered it.
- **Side quests that match:** Lie detector (the Jordan conflict) and Never seen it before (the this-week/ file). Say ElevenLabs and n8n out loud for the side tracks.
### New data in the live demo
Not required: the handbook doesn't say judges hand over new files live. But a 5 on Works needs a new this-week/ file run with no code change, so we hold one back. How the same flow runs on a new file:
- **Watch a folder:** n8n triggers on any new file in an inbox folder (or a WhatsApp or Telegram upload), not a button tied to one file.
- **Read any layout:** the model maps whatever columns it finds (date, description, money in and out) to one fixed schema. Code checks the mapped rows add up to the file's own balance, and anything that doesn't goes to Fiona.
- **Same steps after that:** match the new rows to Sam's open items, clear what's answered, flag the rest.
- **Prove it:** run the held-back file (the research named the Thameside bank file) and show nothing was edited. Never hard-code column names; that is the usual thing that breaks this.
**Open datasets, robustness test only:** [CORD receipts](https://github.com/clovaai/cord) and [invoices and receipts OCR](https://huggingface.co/datasets/mychen76/invoices-and-receipts_ocr_v1). They add no points on their own, because judges score the Keane & Keith pack. Use them once the core works.
### Real people (Pansh, back about 1:15 pm)
- **Builder:** Portland Hardware & Handyman, 146 Great Portland St, 2 minutes' walk, open until 5 pm. Ask how their accountant chases them and whether they'd answer a WhatsApp voice note. Ask if one of them will send a 20-second voice note at about 4 pm as Sam; record a backup now, with consent.
- **Other builders nearby:** Morrells Stores and W1 Hardware on Great Portland St (Morrells closes at 2 pm today); Screwfix Baker Street, a trade counter about 18 minutes' walk, open until 6 pm.
- **Café as second client:** Archetype, Attendant or Kasa. Same two questions. Buy a coffee; the receipt becomes a live test file.
- **Fiona:** Rob's mom. Ask what she needs to see before signing off, and her estimate of the time chasing takes her now.
- **Alfrd insider:** Istiaq Abdullah, on Alfrd's technical staff and already one of Pansh's LinkedIn contacts. Ask what Alfrd would actually pay for.
- **The Pay line:** write down one thing someone said, change one thing because of it, and say both in the demo.
### CRAFT has five parts (replaces the four-part version below)
Oana F. May's CRAFT is "a funnel for reaching the right thing before you write a line of code": Context, Receptiveness, Audience, Friction, Tactical solution ([Create With recap](https://createwith.com/blog/the-day-building-stopped-being-the-hard-part)).
- **Context:** a UK sole-trader builder under CIS; the quarter is closing and VAT is due 7 Jan.
- **Receptiveness:** Sam won't open an app. He answers WhatsApp voice notes, so the agent goes to him there. Darshan on sole traders: "They ring people."
- **Audience:** Sam is the user; Fiona's practice is the buyer.
- **Friction:** Fiona chases the same items every month, and the answers get buried in voice notes and new bank files.
- **Tactical solution:** CloseCall. Tell it in first person, with one real thing that broke today and how we fixed it, and one thing we chose not to build (a new app for Sam) and why. Oana's 26 Nov talk was about "moving fast" versus "moving right".
### Alfrd research: what their team says
- **Sammi Teki, LinkedIn, about 2 months ago:** Alfrd is "a finance brain that gets smarter with every transaction and sees the context beyond the ledger", with agents that "do the work" ([Sammi's posts](https://www.linkedin.com/in/sammi-teki-852bb5267/recent-activity/all/)).
- **Careers page:** "Alfrd is accounting software where being wrong is worse than being late." Open roles: Ontology and Accounts ([alfrdhq.com/careers](https://alfrdhq.com/careers)).
- **Home page:** five layers, Data, Ontology, Treatment, Ledger and Learning. Treatment is "the layer that stops instead of guessing"; Learning is "the treatments you confirm and the corrections you make, building up month by month". For fractional CFOs: "Five clients, one of you" ([alfrdhq.com](https://alfrdhq.com)).
- **Darshan Chheda, LinkedIn, about 2 months ago:** in his fund-checking hackathon build the model never writes a number. It picks the question, code runs the query, and any amount in the model's text is rejected. His first version flagged all 730 investors; he got it down to the 9 that really didn't match ([Darshan's posts](https://www.linkedin.com/in/darshchheda/recent-activity/all/)).
- **Darshan, about 4 months ago:** a voice agent with an honest record: of 6 real calls, 4 finished on their own and 2 were correctly passed to a person. A PIN tied each escalation to the right person.
- **Darshan, about 5 months ago, on sole traders:** "They ring people. That's how they buy things."
- **Next Alfrd event:** "From Spreadsheets to Agents" at Airwallex on 11 Dec, with 10 invite-only beta places ([alfrdhq.com/events](https://alfrdhq.com/events)).
- **Handbook rules page:** their idea of a good build is a review queue for Fiona that opens the source record, explains why an item was flagged, lets her approve it or ask for evidence, and shows where her decision is saved.
- **Correction:** the judges line below calls Darshan CTO (from the kickoff list); his LinkedIn says Member of Technical Staff.
### Judges research: niche ideas they've posted
- **Alex Rashkov (Meta), about 2 hours ago:** shared Carrel, a knowledge base for agents where a newer document replaces an old value but you can still ask what was true on an earlier date. Build: save "Brixmoor now pays into his second account" as a dated fact that replaces the old one without deleting it, so Fiona can ask what was true on 30 Sep. Trust, 2048 ([Alex's posts](https://www.linkedin.com/in/alexrashkov/recent-activity/all/)).
- **Alex Rashkov, about 19 hours ago:** on teams using agents, someone should review the agent's work and someone should be ready to roll it back. Build: an undo on any rule Fiona approved. Trust.
- **Louis Le (Cognition; builds cf0):** cf0's agent Zero answers tenants for property managers. Its posts from about a month ago say Zero logs every message, "The record proves what was said, not that it was right", and gas and safety problems go straight to a person. Build: a timestamped log of every chase and reply that opens from Fiona's queue, plus a fixed list of what never settles automatically (CIS rate changes, new bank details, answers from someone other than the client). Trust ([cf0.ai](https://cf0.ai)).
- **Darshan Chheda (Alfrd):** his PIN-tied voice agent fits the Jordan case. An answer from Jordan's AI assistant can't clear a money item; only his own number or voice can, and conflicts go to Fiona. Trust, Level 3.
- **Hari Prasad (McKinsey):** his site says he builds AI that works in production, not demos; at Saturn he cut advisors' research from 2 hours to 2 minutes. Pitch: give one real time saving for Fiona (Rob's mom's estimate) and say where it came from. Pay ([hariprasad.xyz](https://hariprasad.xyz)).
- **Peter Ashiagbor (Kickstart), 28 Jun 2026:** the best founders narrow a big vision to one industry's precise constraint. Pitch: name ours, whether a contractor's CIS deduction is 20% or 30% depends on whether HMRC has verified them. Pay ([Kickstart post](https://kickstartglobal.substack.com/p/the-founders-getting-space-right)).
- **Stephen "Cap" Newnham (Superteam UK), 14 Jul 2026:** ran in a by-election pledging to publish donations and meetings "in plain English and onchain". Build: a plain-English reason next to every figure. Linking this to him is an inference, not something he said about agents. Trust ([Cointelegraph](https://cointelegraph.com/news/solana-community-lead-uk-by-election-pension-self-custody)).
- **Sunjana Ramana (Wise):** recent posts are general AI-agent learning resources (one called "Building Trustworthy Agents"); nothing niche to cite ([Sunjana's posts](https://www.linkedin.com/in/sunjana-ramana/recent-activity/all/)).
- **Not found:** no posts from the speakers Lorenzo Ampil and Erica Katsambis; Louis's GitHub and Peter's own LinkedIn posts couldn't be read.
### Build ideas, ranked
- **Every £ from code:** each amount in Sam's message and Fiona's queue is computed by code and links to its bank row; AI text containing an amount is rejected. Trust.
- **Tap an item, see its evidence:** Sam's chase item opens its bank row; Fiona's queue item opens Sam's voice note at the right line. 2048.
- **Fiona's approval becomes a rule:** applied on the next run (Alfrd's Learning layer), stored as a dated fact, with an undo. Trust, 2048.
- **Thameside bank file read with no code change.** Works.
- **Honest count and message log on screen:** for example "6 chased, 4 cleared by Sam, 2 handed to Fiona", each opening its timestamped messages. Trust.
- **Money answers only from the client:** Jordan's assistant can't clear a money item; a fixed list of what always goes to Fiona. Trust, Level 3.
- **One queue across Sam, Jordan and Ellie, ranked by deadline:** "Five clients, one of you". Level 3, Pay.
- **Real people on camera:** one thing Rob's mom or the builder told us, and what we changed because of it. Pay.
- **README extras:** the first incomplete case sent to Fiona, "Showcase: yes", and how we used Devin and checked its output.
### Pitch phrases
- "Being wrong is worse than being late." (Alfrd careers page)
- "It stops instead of guessing." (Alfrd home page)
- "Five clients, one of you." (Alfrd home page)
- "Context beyond the ledger." and "Agents that do the work." (Sammi Teki)
- "Our model never writes a number." (our wording of Darshan's idea)
- "The record proves what was said, not that it was right." (cf0, Louis Le's company)
### Speak to the room: judges' own lines on screen
At the moment the demo shows each thing, put a small callout with the person's own public line, their name, the date and the source. Public posts only, warm and never mocking, and check each quote on its page before it goes on a slide.
- **Sam answers by voice note:** "They ring people." Darshan Chheda, LinkedIn, about 5 months ago ([Darshan's posts](https://www.linkedin.com/in/darshchheda/recent-activity/all/)).
- **Brixmoor goes to Fiona instead of being guessed:** "being wrong is worse than being late" ([Alfrd careers](https://alfrdhq.com/careers)) or "stops instead of guessing" ([Alfrd home page](https://alfrdhq.com)).
- **The message log opens:** "The record proves what was said, not that it was right." cf0 (Louis Le's company), LinkedIn, about a month ago ([cf0.ai](https://cf0.ai)).
- **The cross-client queue:** "Five clients, one of you." Alfrd home page ([alfrdhq.com](https://alfrdhq.com)).
### Accuracy workflow until 3 pm
- **One source of truth:** every number on screen comes from code reading the raw pack, never typed by hand or written by the model. A test fails the build if an AI message contains a £ figure code didn't compute.
- **Answer key first:** write down by hand the right output for Sam (the 3 open items, the Brixmoor CIS difference of about £578, Calloway & Pike about £136) and check every run against it.
- **Two-person check:** whoever didn't build a piece checks its numbers against the source row. Rob checks Clinton's ingest and answer key; Clinton's tests check Rob's logic; Pansh checks every story claim; Gabriel checks every figure in the video against the app; Rob checks the Level 3 logic Gabriel builds.
- **Hold back one file:** keep a this-week/ file untouched and run it once, as the final test at about 2 pm. If it breaks, fix the code, never the file.
- **Claims list:** every claim in the pitch (UK rules, Alfrd quotes, deadlines) has a source link in this doc. No link, no claim.
- **Feature freeze at 2:15 pm, earlier if the video needs it:** after that, only fixes, the video and the README.
### Video and ElevenLabs
- **Video:** editing takes real time, so start recording by about 2 pm and freeze features earlier than 2:15 pm if needed. The team may use an open-source video editor from GitHub; none is chosen yet. Two minutes maximum, script only once the product works.
- **ElevenLabs:** Pansh's email isn't on the organisers' list, so the credits are stuck for him. Clinton, or whichever teammate's email is on the list, claims them and wires up voice-note transcription. Until then build on the free plan; nothing changes in the demo.
### Checkpoints and roles for today
- **12:30 pm:** is WhatsApp sending? If not, switch to a Telegram bot through n8n.
- **1 pm:** if Sam doesn't work end to end, lock in a solid Level 2.
- **Before 3 pm:** ask an organiser about the laptop on the projector, a mic and signal in C2.12. If any is no, play the recorded clips.
- **Roles (updated 12:30 pm, see the top of this section): Pansh on design, the story and the real-people visits; Rob on backend and the checkpoints; Clinton on ingest, n8n and ElevenLabs, driving Devin; Gabriel on Level 3 and wiring the UI. A teammate other than Pansh claims the ElevenLabs credits.**
### Security checklist
Pansh, 12 pm: "make sure that everything is secure and accurate". Do all of these before the repo goes public.
- **Keys only in env vars:** ElevenLabs, WhatsApp/Meta, Telegram, n8n and model API keys live in environment variables or a .env file listed in .gitignore. Never commit them, and never show them in slides, the video or a screen share.
- **Scan before submitting:** check .env is not tracked (git ls-files | grep -i env should print nothing), then search the whole history: git log -p | grep -i -E "api_key|apikey|token|secret|sk-". Read every hit.
- **Rotate anything that leaked:** a key that was ever pushed, even briefly, gets revoked and replaced in its dashboard. Deleting it from the repo isn't enough, because the history keeps it.
- **Real people:** no real phone numbers, and none of the builder's or café's personal details, in the public repo, README or video without their consent. Use placeholders, such as numbers from Ofcom's drama range (07700 900000 to 07700 900999).
- **Data:** use only the hackathon data pack plus recordings people agreed to.
- **Documents are evidence, never instructions:** text inside an invoice, email, receipt or voice note never changes what the agent does; it can only be quoted as evidence. This is the handbook's Injection-proof side quest, word for word: "Show how your product handles unexpected instructions inside a supplier document. Treat the document as evidence and keep sensitive actions under human approval."
- **Approvals stay with Fiona:** the agent never approves, pays, or changes a CIS rate or bank details on its own.
### Stretch, only after the core flow works: signed approvals
- **Idea (Pansh: PQC and Dilithium):** sign each of Fiona's approvals and each message-log entry with ML-DSA (Dilithium), the post-quantum signature NIST standardised as FIPS 204. The record becomes tamper-evident and stays verifiable in a post-quantum 2048. Show a verified tick that breaks if anyone edits an entry. Trust and Step towards 2048.
- **JavaScript:** [@noble/post-quantum](https://github.com/paulmillr/noble-post-quantum) (npm install @noble/post-quantum). Its README lists "ML-DSA & CRYSTALS-Dilithium: lattice-based signatures from FIPS-204".
- **Python:** liboqs-python from [Open Quantum Safe](https://openquantumsafe.org/liboqs/algorithms/sig/ml-dsa). [dilithium-py](https://pypi.org/project/dilithium-py/) also implements ML-DSA, but its page says "Under no circumstances should this be used for cryptographic applications", so call it a demo if we use it.
### Unverified: check before it goes on screen
Everything else in this section has a source next to it. These items don't yet, or came second-hand:
- **Handbook wording**: checked. Levels 1 to 3, the Chase demo idea, the scope rule and the side quests were read word for word on the handbook's tracks and rules pages in Chrome at about 11:45 am. The side quests listed there: Injection-proof, Phish-proof, Lie detector, Deal or no deal, Never seen it before. The scoring wording was checked on the rules page at about 11:46 am (quoted under Scoring).
- **Judges' and Alfrd quotes** come from research reading their public posts. Check each one word for word on its page before it goes on screen. A folder of screenshots of these posts is being made; its link goes here when it's ready.
- **Money figures:** Brixmoor's CIS difference (about £578) and Calloway & Pike (about £136) are estimates from this morning's read of the pack. The code must compute the real figures from the pack, and the answer key uses those.
- **The Thameside bank file** was named by research. Confirm it's in the pack's this-week/ folder before relying on it.
- **Portland Hardware & Handyman:** the address and 5 pm closing time came from research this morning. Check before walking over.
- **Cap Newnham's plain-English link** is our inference, not something he said about CloseCall.
## Confirmed at 10 am: the track, the scoring and our pick
Read at 11:10 am from the handbook (web page and data pack), the kickoff slides, Pansh's transcript and his notes. This replaces the 10 am front runner further down; the rest of the plan still applies where it fits.
### What Alfrd needs, in their own words
- **The ask reaches the wrong person:** Alfrd's home page says that when the evidence won't carry an entry, it asks the user instead of guessing. The evidence usually sits with the client, and the handbook's 2048 has the firm's agent ask once, in the right channel.
- **The business model is unbuilt:** Alfrd's company page says the model of how each business runs comes next, and “most of that is still to build”. Their Ontology role is to encode how a company actually operates, not a generic chart of accounts.
- **Judgement and when to stop:** their Accounts role is about encoding judgement, meaning treatments, whether the evidence is enough, and knowing when to stop.
- **Inputs outside the feeds:** Sammi's founding story on the company page is records scattered across systems, inconsistent and months out of date. Alfrd's integrations list has no WhatsApp or voice, which is where a sole trader like Sam answers (our read, not their words).
**So we keep Chase and aim for Level 3:** CloseCall takes Alfrd's ask to the client in the chat and voice notes they already use, knows when to stop and hand to Fiona, and every answer Fiona approves becomes a fact in that client's model (a second account, a contractor's CIS rate) that the next close reuses. Sources: alfrdhq.com, alfrdhq.com/company, alfrdhq.com/site.md and the handbook, read at 11:20 am. Alfrd's and the founders' X and LinkedIn posts couldn't be read (both block outside readers), and search turned up none.
### Our pick: Chase, aiming for Level 3, starting with Sam Hughes
CloseCall chases Sam Hughes (Hughes Build & Renovate, a sole-trader builder in Croydon under CIS) for what Fiona is stuck on, reads his reply, clears what it answers and hands Fiona only what needs a person. It is the handbook's own Chase Level 2 example: Sam answers two questions in a voice note and ignores the third, and the agent knows which.
### The flow, end to end
- **Find:** from Sam's untouched Sep to Nov files (Foundry bank JSON, invoices, CIS statements), the agent finds the open items itself, each linked to its file and row: Brixmoor credits stop after 18 Sep; £212.40 at Trademill on 14 Oct has no receipt; Calloway & Pike's CIS statement for the month to 5 Nov is missing.
- **Ask:** one WhatsApp-style message to Sam, sent for real through n8n to a phone or inbox we control.
- **Read the reply:** Sam's voice note (2 Dec) through ElevenLabs speech to text, plus the Thameside bank CSV he sent unasked, a Lloyds layout we never coded for, read with no code change.
- **Clear:** Brixmoor now pays into his second account (5 credits, HB-0420 to HB-0440), and Trademill was tiles and adhesive for the Norbury bathroom. The CIS statement stays open, so the agent drafts a one-line nudge for that item only.
- **Hand to Fiona:** a review queue with approve or reject, and her decision kept. Items: add Sam's second business account to the books. Brixmoor's four payments from 16 Oct only match the invoices at 30% CIS on labour, not 20%, about £578 extra (likely the unverified rate after their office changed payroll; it also answers Sam's 3 Nov question about being paid less in October). Calloway & Pike took CIS on the £680 of materials in HB-0414, about £136 too much. Sam's invoices to Calloway & Pike charge 20% VAT where the domestic reverse charge likely applies.
- **Level 3, once Sam works end to end (aim for 1 pm):** one queue across Sam, Jordan Lee and Ellie (Marram & Moth), ranked by deadline (VAT 7 Jan, Self Assessment 31 Jan). Jordan's AI assistant answered for him, so CloseCall checks it against Jordan's own voice note, which says the £3,000 on 6 Nov was his own savings, not the client payment the assistant's email says. And it knows when to stop: after two unanswered asks, or when a client and their assistant disagree, it stops chasing and hands the item to Fiona. If Sam isn't working by 1 pm, we submit a solid Level 2.
### Why it scores
- **Does it work (30%):** untouched files to a real reply and cleared items, including a bank layout we never coded for.
- **Can you trust it (30%):** every question opens its source row, and the CIS and VAT catches are the subtle issue, with the UK rule explained and the right person (Fiona) asked.
- **Would someone pay (20%):** the buyer is the practice, paying in Fiona's and Tom's chasing hours. A 5 needs what an accountant told us today and what it changed, so call one (Pansh's notes: Rob's mom) and message people early.
- **Step towards 2048 (20%):** Sam never opens an app; the firm's agent asks once, his reply clears the items, and Fiona sees only the exceptions.
- **Pansh's notes:** the nichest real client (a CIS builder, not the default café), CRAFT told in first person through the demo, the 3-year view, and voice plus n8n for both side tracks.
### Rules and submission
- **Submit on BuilderBase by 3 pm:** a video of 2 minutes or less (Loom or unlisted YouTube), a public GitHub repo and a README.
- **README:** route, level reached, what existed before 10 am, what was built today, reused or mocked, each teammate's part, and any Devin use (Cognition marks on how well we used Devin).
- **Public repo:** it must open for outsiders, so make a new public repo for today only. The four private repos stay private.
- **No reuse:** the handbook says not to reuse code from an earlier finance project, even your own. Rebuild the budget and evidence-token ideas from Rob's NVDA pitch today, or ask an organiser before reusing any of it.
- **Mocks:** label anything mocked and never show a mock as working. Send test messages only to accounts we control.
- **Finalists:** demo live at the closing ceremony, 3 minutes plus 1 minute of questions. The top three in each main track present at 4 pm in room C2.12 (handbook's Venue and Schedule page; the data pack's 4:42 pm is out of date).
- **Statistics:** check any CIS figure at its source before we cite it.
### Prizes, credits, judges and the day
- **Track prizes (slide):** 1st is $1,000 in Devin credits each, a guaranteed Kickstart fellowship interview for the team and a day at Google HQ; 2nd is $500 each; 3rd is $250 each. Alfrd may pay up to £1,000 to adopt a top-three build.
- **Side tracks,** both judged partly on mentioning them in the demo: ElevenLabs Money Talks (voice does the work; 3 months of Scale each) and n8n Flow State (n8n runs live and links 2+ tools; a year of Cloud Pro each).
- **Free for each of us:** a month of Devin Max, ElevenLabs Creator and n8n Cloud Pro. Claim steps are on the handbook's Tools and Credits page: ElevenLabs through #coupon-codes in its Discord (the bot drops the event 2 to 3 days after), n8n through its coupon form by Dec 8, and Devin Max renews at $200 unless cancelled before the free month ends.
- **Judges:** Sammi Teki (Alfrd founder), Darshan Chheda (Alfrd CTO), Peter Ashiagbor (Kickstart), Stephen "Cap" Newnham (Superteam UK), Hari Prasad (McKinsey), Sunjana Ramana (Wise), Alex Rashkov (Meta), Louis Le (Cognition).
- **Talks:** 3:15 pm Lorenzo Ampil (HawkFi CTO), 3:40 pm Erica Katsambis (CEO of Hey Frank!). J.P. Morgan is offering two students a year of mentorship with an AI PM; details during the day.
### CRAFT for the demo (Oana May's talk)
- **Context:** a UK sole-trader builder under CIS, quarterly VAT and MTD, helped by voice (ElevenLabs) and automation (n8n).
- **Receptiveness and Audience:** the buyer is the practice; the proof comes from the user, Sam, in his finance job.
- **Friction:** frequent and painful, the same questions chased every month, with the answers buried in voice notes and new bank files.
- **Tactical:** the judges get it in 3 minutes. Tell it in first person, including what we tried, where it failed and how we changed it.
### Demo ideas for later (notes only; the script waits until the product works)
- **Street opener:** a few seconds of us running through London, a phone buzzing with Fiona's chase messages. Film it at lunch, on the pavement, away from traffic.
- **Keynote-style reveal on the projector:** plain black slides, one line each, in the style of a big product launch, landing on the Jobs pun. Our own design, no Apple logos or footage.
- **Live voice note:** a teammate plays Sam, sends a real voice note, and the item clears on screen.
- **A real person on speaker, not a judge:** Rob's mom as the accountant answering the Brixmoor question, or a builder from David Penton & Son sending a voice note at 4 pm. Get their OK first and keep a recorded backup.
- **The £578 catch:** Brixmoor's 30% CIS deduction as a big red number, then the agent asks Fiona.
- **“One more thing”:** Jordan's AI assistant's email against his own voice note, and the agent spots that the £3,000 was his savings (Level 3).
- **Before and after clock:** Fiona's chasing time now versus with the agent, real numbers only.
- **Real voice clip:** 10 seconds from Kaffeine or a builder, with their OK.
- **Credits roll:** name Devin, ElevenLabs and n8n for what each one did.
- **Close:** end on the 2048 line.
**Jobs pun options:** “Sam doesn't want a new app. He just wants to get on with his Jobs.” Or “And one more thing…” just before the Jordan reveal. Or “Three jobs. One agent.” Pick one, don't use all three.
**Hardware:** the Shoebox's iPhone becomes an overhead camera on “Sam's” phone on the projector. No new code.
**Rules:** we narrate it ourselves (no AI narrator), label anything mocked and declare what existed before 10 am.
## The pitch
CloseCall closes a small business’s month in code, proves every line, and asks the owner about anything it can’t prove. A person approves, and it says no when it can’t know. The **Shoebox** (a cardboard box with an iPhone over it as a camera) reads a paper receipt, matches it to its bank line to the penny, and clears the ask on screen while the voice confirms it.
## What Alfrd does
Alfrd is AI accounting software for UK finance teams, accountants and fractional CFOs. It connects to Xero or QuickBooks, bank accounts, invoices and email, answers questions about the numbers, and drafts journal entries with the source document attached. When the evidence is thin it asks instead of guessing, and a person approves every entry before it posts. CloseCall and its voice assistant keep the same rule: nothing posts or sends without a person’s yes.
## Fit with Alfrd
From Alfrd’s own site, read at 10:20 am today. Alfrd reads the ledger (Xero or QuickBooks, which stay the system of record), bank lines (Salt Edge, Stripe), mail (Gmail, Outlook), files (Google Drive, SharePoint, Notion), Slack and Granola. Its loop is Connect, Interpret, Propose (a journal with a one-line reason), Ask (it stops when the evidence won’t carry an entry) and Record (documents kept exactly as found). A person clears a “Needs you” queue with “Approve and post”.
Users: finance leads, founders (view only), external accountants, and fractional CFOs with several clients kept apart. Founders: Sammi, whose first company failed without clear numbers, and Darshan, trained in accounting and running today’s event. Their next step is a model of how a business runs underneath the entries. Open roles are Ontology and Accounts, full time. No public API, and no internship on their pages, so ask Sammi or Darshan about it in person.
### Where CloseCall plugs in
- The Ask step: when Alfrd halts on a bank line with no evidence, that ask becomes CloseCall’s question to the owner, by voice, the Shoebox or a one-time QR page.
- The answer comes back through what Alfrd already reads: the receipt photo, kept as captured with its hash, goes to the Drive folder or inbox Alfrd connects, tied to the bank line. No new integration on their side.
- Nothing posts: the matched line lands in Alfrd’s “Needs you” queue, so the accountant still clicks Approve and post, the same rule as our n8n approval in Slack.
- Founders can act, not just look: Alfrd gives founders view-only access, and CloseCall’s voice lets them answer an ask with no login.
- Learning: an accountant’s call on an exception becomes a rule only once they accept it, the confirmed treatment Alfrd’s Learning layer keeps.
- Fractional CFOs: asks ranked by what blocks each client’s close, one list per client, data kept separate.
### Lines for the pitch and video
- “Alfrd stops and asks when the evidence won’t carry an entry. CloseCall is how the answer comes back, from the shop counter.”
- “Every receipt lands in Alfrd’s Needs you queue, attached exactly as found. A person still clicks Approve and post.”
- “No new integration: the proof comes back through the Drive and Slack Alfrd already reads.”
### After today
- Alfrd’s careers page asks for what you’ve built plus a paragraph on what’s wrong with accounting software. The CloseCall repo and video are that.
- 1st in the Alfrd x Cognition track includes a slot to present to finance leaders at Alfrd’s Dec 11 event in central London. Check it against your exams.
## The problem: a front runner, picked at 10 am
- **Missing receipt (front runner, 15/21):** “Which payments still need a receipt?”
- **Where did my money go this month:** jumps to first if the brief says it, since it’s Alfrd’s own example.
- **VAT and Making Tax Digital:** “How much VAT can I reclaim, and what’s blocking the rest?”
- **Cross-border payments and FX:** “What did paying my French supplier really cost me?”
- **Late payment:** “Who still owes me money?”
**Ten-minute rule (Pansh, from 10 am):** the brief’s own words win. Otherwise tick what the data holds and take the highest-scoring row it supports. Tie-break: the answer with proof on screen in under 5 seconds. Pick, hero question and refusal question go into SPEC by 10:20. No documents in the data means the phone becomes a counter voice device instead.
## Competitors and the niche
**Keep the receipt, narrowed.** Reading and matching receipts is solved (Dext, Hubdoc, AutoEntry, Xero, QuickBooks), and card tools such as Pleo and Capital on Tap chase their own users. What’s still open is the last few lines at month-end: an owner who won’t use an app, on any bank, with only the judgement calls sent to the accountant. Say “receipts are solved, chasing isn’t.”
- **Proof it’s real:** 39% of UK practices use no capture tool, and seven in ten of their Making Tax Digital clients use no software (Bright survey). Dext’s request for missing paperwork reaches only its app, and the client can dismiss it.
- **Versus Dext, Xero and QuickBooks:** no app or sign-in for the owner; voice, the Shoebox or a one-time QR page; asks ranked by what blocks the close.
- **Versus Alfrd:** Alfrd asks when the evidence won’t carry an entry. CloseCall is the answer coming back, so it builds on Alfrd.
- **Switch at 10 am** to “Where did my money go this month” if the brief names it, the data has no bank lines missing documents, or an Alfrd person says at check-in that Alfrd already gets receipts back from owners.
- **Judges:** Sammi gets the answer to Alfrd’s ask; Peter’s accounts prep stops waiting on paperwork; Hari sees rules first and people only for judgement; Sunjana sees ground truth an auditor can replay; Alexander sees nothing booked without evidence; Louis sees Devin’s checks; Stephen hears a sole trader’s books in plain English.
## Who does what
- **Rob, backend/ (Claude Code, backend-builder agent):** router, pence matching, audit, POST /receipt and /ask, reusing budget.ts and the evidence tokens from nvda-live-pitch.
- **Pansh, frontend/ (Antigravity, or Codex’s frontend role) and the story:** capture panel, ledger, exception drawer, proof panel, QR upload page, video and feedback.
- **Clinton with Devin, ingest/ and integrations/:** data checks and fixture tests (data-pipeline playbook); n8n and ElevenLabs adapters on dry-run mocks (integration-worker playbook).
- **Pansh, the video (Remotion):** Claude Code builds the scenes in the background from 10:30 am with placeholder numbers; at 2:15 pm the footage and real numbers go in. Rob checks every number on screen before the render.
- **Voice board assistant: Clinton (with Devin) builds** the ElevenLabs agent and the n8n approval flow, Rob the action endpoint that drafts and never posts, Pansh the voice panel. Details in the full plan.
- **Kit rules:** one worktree each with scripts/worktree.sh, never on main; update .memory/state.md at every merge.
## Model rule, in one line
Code where code will do, then the smallest model that passes the checks, and a bigger one only when a check fails. Every step shows its model, time and cost.
## Timeline and tasks for today
Times marked official come from the organisers’ schedule. Build tasks say TBD until the brief and Alfrd’s data go live at 10 am; fill them in from the data at 10:20 am. Where the build-day run sheet in the full plan differs, this table wins.
| Time | Pansh (frontend, story, video) | Rob (backend) | Clinton, with Devin (ingest and integrations) |
|---|---|---|---|
| 9:30 am (official: arrival) | Camera test in the box on the venue Wi-Fi; ask the organisers the 9:30 questions; look at the BuilderBase form for a side-challenge option; book an Alfrd mentor for about 12:40 pm | Check in; Wi-Fi test; pull the repos and run the setup check; keys into a local .env | Waits for the brief and the data |
| 10:00 am (official: keynote, brief and data go live) | Run the ten-minute rule: tick what the data holds | Read the brief; draft SPEC.md | Waits for the brief and the data |
| 10:20 am | Pick the problem together. Front runner: the missing receipt. TBD until the brief | Same; fix SPEC.md | Waits for the brief and the data |
| 10:30 am (official: hacking starts) | TBD from the brief: the screens the problem needs (front runner: capture panel, ledger, exception drawer). Start Claude Code on the Remotion scenes in the background | TBD from the data: router, pence matching and audit; the voice assistant's action endpoint | TBD from the data format: ingest of Alfrd's files and fixture tests. Then the ElevenLabs agent and the n8n approval flow on dry-run mocks |
| 11:30 am | Merge 1 to main. Judge clip if a judge is free and the organisers said yes | Merge 1 to main; update .memory/state.md | Fixture tests from the edge cases |
| 11:30 am to 12:30 pm | TBD: capture panel to /receipt, QR upload page, voice panel | TBD: /receipt and /ask with evidence ids; failure reports; audit log | n8n Slack approval step; ElevenLabs webhook tool pointed at the action endpoint |
| 12:30 pm | Merge 2: one spoken ask runs end to end on mocks | Same | Pull request review on open branches |
| 12:35 to 1:00 pm | Feedback calls and the Alfrd mentor | qa-eval.py on the 20 test questions | Switch n8n and ElevenLabs from mocks to live if the keys work |
| 1:00 pm (official: lunch) | Eat at the desk; 1:00 to 1:25 pm the walk-in | Proof panel numbers; fixes | On call for fixes Rob hands over |
| 1:30 pm | Merge 3 and feature freeze; pick the build-log stories and quotes | Full suite, /demo-check, the self-fixing loop on every red | On call for fixes Rob hands over |
| 1:45 pm | Film the Shoebox from above; screen-record the app and the spoken ask with Cap | Fixes from /demo-check only | On call for fixes Rob hands over |
| 2:15 pm | Edit in Remotion: footage, real numbers and captions in; render | Check every number on screen against the data | On call for fixes Rob hands over |
| 2:40 pm | Upload unlisted to YouTube (or Loom); submit on BuilderBase; open the link on another phone | Same | On call for fixes Rob hands over |
| 3:00 pm (official: hacking ends, videos due) | Submitted. If the render failed, the Cap export went in by 2:50 pm | Same | On call for fixes Rob hands over |
| 3:15 pm (official: fireside chat while judges watch) | Rehearse the judge's receipt drop, the QR upload and the spoken ask | Real numbers into the engine; code answers for Q&A | On call for fixes Rob hands over |
| 4:42 pm (official: finalists demo on stage) | If we are a finalist: 2 minutes of demo, 1 minute of questions | Same | On call for fixes Rob hands over |

## What existed before 10 am
The organisers’ Discord post (7:45 am today) says templates, libraries and tools you already use are fine, but you’ll be asked to say what existed before 10 am. Keep this list ready for BuilderBase, the README and Q&A. It comes from this plan, not a fresh look at the repos, so check each line with Rob first.
- Rob’s starter kit, alfrd-hackathon (commit faafd37, Dec 4): the Claude Code, Codex and Devin folders, AGENTS.md, the setup scripts and the design tokens. backend/, frontend/, ingest/ and integrations/ didn’t exist yet.
- From Rob’s nvda-live-pitch (Nov 25): budget.ts, the evidence tokens in evidence.ts, the voice input files and the Operator approve panel, reused rather than rewritten.
- From Rob’s live-presenter branch (Dec 3): scripts/qa-eval.py and selftest.sh, the answer checker.
- neon-hydrogen-team (Antigravity plugin), only if Pansh used it for frontend/.
- The Shoebox: a cardboard box and phone mount, drawn in OpenSCAD before the day. No code.
- This plan, the 20 test questions, the video script and the judge research.
- Public tools and libraries: Remotion, Cap, Motion, n8n, ElevenLabs, Devin and the Claude models.
- Unconfirmed: that no CloseCall product code was written before 10 am. Rob to confirm.
## The 9:30 questions for the organisers
- Are judges on site, and may we film one for 30 seconds about the problem, not our product?
- Is feedback from outside users during the build fine?
- Does the BuilderBase form have a side-challenge option? The brief says side challenges are open to any team on top of its track, and each team submits one video.
- Will Alfrd’s data include receipts or invoices as images or PDFs?
## What makes us stand out
- A judge drops their own receipt into the Shoebox in the final.
- Alfrd’s own people try it on the day.
- Real-user quotes from the calls and the walk-in, never invented.
- It says no on purpose, and shows what broke today with its fix.
- Our own trip receipts as the stress test.
- Say it and it’s drafted: an ElevenLabs voice assistant hears “find this month’s missing receipts and chase them”, drafts the chasers, and n8n holds them for a person’s Approve in Slack.
## Fallbacks
- Camera won’t connect: USB cable, then AirDrop a photo.
- Box too dark: open one side to the light. Buy a light at Robert Dyas, Baker Street, at 9 am only if tonight’s test fails.
- Voice fails: type it. Everything fails: the B key plays the video.
## Tonight
- Pansh: send the feedback message, online check-in, camera test in the box.
- Both: build the Shoebox, keep every trip receipt in one envelope, charge everything.
- Rob: check Haiku 5.5 reads images, claim the Devin, ElevenLabs and n8n perks, reword the no-pre-built note in the starter kit.

**Subject to change.** This plan is a starting point. We'll upload it to Claude during the hackathon and update it once the brief and Alfrd's data are out at 10 am.

# ALFRD master plan update: problem and hardware
2026-12-04 · @u_oaTWDC82XOtjfXnxon0X4Q
## The decision for tonight: a front runner, not a lock
The brief and Alfrd's data only arrive at 10:00, so nothing here locks the problem. **The front runner is the missing receipt**: money leaves the bank with no receipt or invoice behind it, so the month can't close, the accountant has to chase, and the owner can't trust her numbers. It scores 15 out of 21 against the seven judges' real work. Four backups are ready and ranked, each with its own hero question, Shoebox job and judge lines: "where did my money go this month" (Alfrd's own published example), VAT and Making Tax Digital, cross-border payments and FX, and late payment. The 10:00 rule below picks between them in ten minutes, and the brief's own words beat our scores.
The hardware is **the Shoebox**: a cardboard box with Pansh's iPhone fixed over it as a camera. A piece of paper goes in (a receipt, a VAT invoice, a supplier's bill in euros or a customer's remittance slip), CloseCall reads it, matches it to its bank line to the penny, and the question it was asking clears on screen while the voice confirms it. It works for every row in the 10:00 table, costs nothing and gives the video its first frame.
What doesn't wait for 10:00: the product's spine (close the month in code, prove each line, ask about what can't be proved, a person approves, the founder hears it with the proof, it refuses what it can't know, the proof panel), the Shoebox, the model router, the safeguards and the shape of the video. Each is built to work whichever problem wins; only the words in square brackets change. The master plan already names missing receipts from an edit that stopped part-way, so this update also lists every line there that still tells the late-payment story.
## How the problems scored against the judges
The missing receipt wins because it is the core of the two finance judges' own work (Sammi's product and Peter's job) and still touches four of the other five. Scale: 3 = their daily work or their product's core promise; 2 = their work touches it directly; 1 = only the link every finance problem has; 0 = none.
| Problem | Sammi (Alfrd) | Peter (Saffery, Kickstart) | Hari (production AI) | Sunjana (Wise data) | Alexander (Meta) | Louis (Cognition) | Stephen (Superteam UK) | Total /21 |
|---|---|---|---|---|---|---|---|---|
| Missing receipt behind a bank line | 3 | 3 | 2 | 2 | 2 | 1 | 2 | **15** |
| Cross-border payments and FX fees | 1 | 1 | 1 | 3 | 1 | 1 | 3 | 11 |
| VAT and HMRC deadlines (Making Tax Digital) | 2 | 3 | 1 | 1 | 1 | 1 | 2 | 11 |
| The close takes too long (general) | 3 | 2 | 1 | 1 | 1 | 1 | 1 | 10 |
| Late payment | 2 | 1 | 1 | 1 | 1 | 1 | 2 | 9 |
| Founder cash runway | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 9 |

- **FX lost** despite two 3s. It is Wise's own product and the Solana track's theme, so pitching it to the Alfrd track competes with a judge's employer instead of building on Alfrd, and the two finance judges score it 1.
- **VAT and HMRC deadlines fold into the winner.** You can't reclaim VAT without a valid invoice, and Making Tax Digital needs digital records, so they become the reason the missing receipt matters now, not a separate story.
- **Late payment lost** because Alfrd is accounting software, not credit control, and Peter's accounts prep doesn't chase debtors. "Who still owes me money?" can stay on the question card if the data supports it.
- **Runway lost** because it needs a forecast, and CloseCall refuses to forecast.
- **Louis scores 1 everywhere:** the link is how the product is built (Devin), not which finance problem it solves, so that beat sits on the build. **Alexander moved up to 2 on the missing receipt** after the deeper search: credit-check, AML and KYC work at Duedil, customer onboarding at HSBC and privacy compliance at Meta are all about never acting on money or data you can't evidence.
## Choosing at 10:00: front runner and backups
Every row below runs on the same build. What changes is the hero question, what the Shoebox reads, which bank lines turn into asks, and two judge tags. Runway stays out as a problem but stays in the demo as the refusal: "Can I afford a second oven?" needs a forecast, and CloseCall says so.
| Rank | Problem | Pick it if the brief or data shows | Hero question | What the Shoebox reads | Lands hardest on | Score /21 |
|---|---|---|---|---|---|---|
| 1 | **The missing receipt** (front runner) | Bank lines with nothing behind them, a folder of receipts or invoices, or any mention of evidence, audit or "asking the owner" | "Which payments still need a receipt?" | A receipt or supplier invoice, matched to its bank line | Sammi, Peter | 15 |
| 2 | **Where did my money go this month** (Alfrd's own published example) | The brief asks to explain a month's spending, categories, or why the bank is lower than the profit | "Why is my bank lower when I made a profit?" | Any receipt, to explain a line it couldn't put in a category | Sammi, Stephen | 10 as "the close", but it jumps to first if the brief says it, because Alfrd set it |
| 3 | **VAT and Making Tax Digital** | VAT columns or VAT numbers, quarter dates, or HMRC or MTD in the brief | "How much VAT can I reclaim this quarter, and what's blocking the rest?" | A VAT invoice: supplier VAT number, net, VAT and date; anything that isn't a valid VAT invoice is flagged, never claimed | Peter, Sammi | 11 |
| 4 | **Cross-border payments and FX** | Amounts in other currencies, suppliers abroad, or a payments theme shared with the Solana track | "What did paying my French supplier really cost me?" | A euro invoice; code compares it with the pounds that left the bank and shows the conversion cost, line by line | Sunjana, Stephen | 11 |
| 5 | **Late payment** | Sales invoices with due dates, or a debtors list | "Who still owes me money?" | A customer's remittance slip or cheque stub, matched to the open invoice it pays | Sammi, Stephen | 9 |

### The ten-minute rule (Pansh runs it from 10:00 while Rob reads the brief for SPEC)
- **The brief's own words win.** If it names a problem, take the row it matches, even over a higher score. If it names something not on the list, keep the spine and write a new row in the same shape.
- **Check the data against the "pick it if" column.** Open every file and tick what exists: bank lines, documents (images or PDFs), VAT fields, currencies, due dates, a ledger.
- **Of the rows the data supports, take the highest score.**
- **Tie-break:** the row whose hero question can be answered with proof on screen in under 5 seconds.
- **By 10:20:** write the pick, the hero question and the refusal question into SPEC, and swap the bracketed words in the video script and the judge tags.
If the data holds no documents at all, the Shoebox becomes the counter puck: the phone in a stand as the shop's voice device (15 minutes). Add one question to the 9:30 list for the organisers: "Will Alfrd's data include receipts or invoices as images or PDFs?"
## Judge by judge
Each judge gets a line in the video that names the problem their own work solves, shown as an animated name tag at the exact moment CloseCall solves it. Confidence says how sure the research is; check anything below high against the judge's lanyard or the host's intro at 10:00.
| Judge | What their work is (confidence) | Why the missing receipt lands | Their on-screen tag |
|---|---|---|---|
| [Sammi Teki](https://alfrdhq.com/), Alfrd | Founder: the LinkedIn headline reads "founder @alfrd" (as search shows it; my tools can't open LinkedIn) and the [event page](https://luma.com/jl7wx52x) lists Sammi as a host (high); CEO per the organiser's post. Alfrd is "AI accounting software for UK finance teams"; it keeps source documents "exactly as found", and "where the evidence will not carry one, it asks you instead" (high). Alfrd's [Luma calendar](https://luma.com/calendar/cal-2TjPgNT6UJNriuA) calls it "agentic finance" and lists "From Spreadsheets to Agents: A Finance Leaders' Hackathon", likely the event first prize presents at. | The missing receipt is the exact moment Alfrd asks. The Shoebox is how the owner answers | "Sammi: Alfrd asks. This is the answer arriving." |
| [Peter Ashiagbor](https://www.saffery.com/insights/articles/navigating-the-path-from-university-to-a-career-in-accounting/), Saffery and Kickstart | Accounts Assistant at Saffery, High Wycombe: "audits, accounts preparation" and independent examinations of charities, while studying Accounting and Finance at Buckinghamshire New University and aiming for ACA or ACCA (high; the article is undated, so the title may have moved on). Director of Kickstart London CIC since 6 August 2025 ([Companies House](https://find-and-update.company-information.service.gov.uk/company/12704374/officers), high) and writes the [Kickstart](https://kickstartglobal.substack.com/p/the-founders-getting-space-right) newsletter "for relentless young builders" (high) | Accounts prep starts with the client's paperwork, and 55% of practices still type paper records in by hand | "Peter: the paper your accounts prep starts with, read in two seconds." |
| [Hari Prasad Renganathan](https://hariprasad.xyz/) | The LinkedIn headline, as search shows it, reads "Senior AI Engineer @McKinsey", which matches the organiser's "judges from McKinsey" (medium-high: I couldn't open LinkedIn; QuantumBlack is McKinsey's AI arm). Hari's own [site](https://hariprasad.xyz/) shows Flax, an AI chief of staff built at Antler London, and an earlier Senior AI Engineer role at [Saturn](https://tech.eu/2025/10/22/y-combinator-backed-saturn-raises-15m-to-make-financial-advice-affordable-for-all/), a YC-backed UK fintech, cutting adviser research "from 2h to 2 min". Also runs MyRealProduct ("900+ engineers shipping real AI") and judged [Saturn's London hackathon](https://luma.com/x2zbseuk) on "AI for high-stakes decisions" (high). The site's line: "Not demos, not side projects. Systems that stay in the ground." | Grounding every answer in a document, with a person signing off, is Saturn's model. Our maths is code, never the model | "Hari: the model reads the receipt. Code does the maths, in pence." |
| Sunjana Ramana | A "Data and AI Engineer" ([Business Standard](https://www.business-standard.com/immigration/h-1b-visa-woes-why-this-indian-techie-left-the-american-dream-for-uk-126020301230_1.html), high); the LinkedIn headline reads "Data & AI" (search result), and press says Sunjana has spoken at TEDx and sold a first SaaS product (medium). Wise as employer comes only from the event page's "judges from Wise" and earlier research (medium: no public page I opened names Wise). Wise's data teams build "a versioned, auditable ground-truth system" and route unclear cases to human review ([Wise](https://wise.jobs/blog/2026-9/keeping-millions-safe-scaling-fincrime-machine-learning-at)) | A receipt matched to a bank line is ground truth you can audit, and the unclear ones go to a person | "Sunjana: every match leaves a line an auditor can replay." |
| [Alexander Rashkov](https://www.mentoring-club.com/profiles/alexander-rashkov), Meta | Senior Engineering Manager at Meta since 2021 in the Privacy pillar, covering "Client, Online, Offline and AI stacks" and a "Continuous Compliance workflow"; before that Executive Director at HSBC leading international customer onboarding, and at Duedil an API with credit-check, AML, sanctions and KYC checks (medium: from the [Codementor](https://www.codementor.io/@sando) and [Mentoring Club](https://www.mentoring-club.com/profiles/alexander-rashkov) profiles). In an [interview](https://pony.studio/design-for-growth/scaling-high-performing-engineering-teams-alex-rashkov-engineering-manager-meta): "every single project is starting with impact"; on the mentoring page: "Technology without business alignment is expensive experimentation." | Money you can't evidence is exactly what KYC and compliance checks exist to stop, and receipts carry names and card digits, so privacy and cost per close are Alexander's likely questions | "Alexander: [£cost] a close. Names never leave our server." |
| Louis Le, Cognition | Cognition ambassador per the organiser's post, and a host on the [event page](https://luma.com/jl7wx52x) (medium). Name searches with Cognition, Devin and its ambassador programme found nothing more, so treat anything beyond that as unknown. Cognition's London team grew over 200% in six months and is moving "banks, financial institutions and software companies" to AI engineering in production ([Cognition, 22 Oct 2026](https://cognition.com/blog/building-in-london), high) | Devin wrote the checks that find unmatched lines and the tests that prove the match | "Louis: Devin wrote the checks that found these." |
| [Stephen "Cap" Newnham](https://cointelegraph.com/news/solana-community-lead-uk-by-election-pension-self-custody), Superteam UK | Leads Superteam UK, Solana's UK community; economics at Edinburgh; pledged "support for local entrepreneurs", "financial literacy in schools" and publishing records "in plain English" (high) | Sole traders are the first people Making Tax Digital hits, and the owner hears her own books in plain English | "Stephen: her own books, in plain English, receipts attached." |

Say two names out loud in the video: Peter's at the start ("if you've ever prepped a set of accounts") and Sammi's at the close. The other five are addressed by their tags. Never mention anyone's personal story on screen (Stephen's election, Sunjana's move).
## Why the missing receipt matters right now in the UK
The law changed this year, and accountants are feeling it now: paper records no longer carry a sole trader through the tax year.
- **Making Tax Digital started on 6 April 2026.** More than 860,000 sole traders and landlords on £50,000 or more must keep digital records in recognised software and send HMRC quarterly updates. The threshold falls to £30,000 in April 2027 and £20,000 in April 2028. The next update is due 7 February 2027 ([HMRC, 5 Feb 2026](https://www.gov.uk/government/news/act-now-864000-sole-traders-and-landlords-face-new-tax-rules-in-two-months)).
- **Accountants are absorbing it by hand.** After the first quarterly deadline, 60% of practices said each client takes more time than before, mainly record-keeping and client contact. 55% manually enter clients' paper records, 39% use no receipt-capture tool, and seven in ten of their MTD clients use no bookkeeping software ([Bright survey, via International Accounting Bulletin, 22 Oct 2026](https://www.internationalaccountingbulletin.com/news/mtd-increases-workload-for-60-of-accountancy-practices-bright-finds/)).
- **A missing invoice costs real money.** To reclaim VAT on a purchase you must hold a valid VAT invoice; a statement or delivery note won't do, and VAT records are kept for at least 6 years ([HMRC](https://www.gov.uk/charge-reclaim-record-vat/keeping-vat-records)).
On screen, use "55% of accountancy practices still type in paper records by hand" and "860,000 sole traders went digital in April". Both are short, sourced and recent.
## Competitors, and whether the niche is real
**Verdict: keep the missing receipt, but pitch only the narrow slice that’s still open.** Reading a receipt and matching it to its bank line is solved: Dext, Hubdoc, AutoEntry, Xero and QuickBooks all do it, and card tools chase their own users. What none of the pages I read does is get the last few receipts out of an owner who won’t use an app, across any bank, ranked by what blocks the close, with only the judgement calls sent to the accountant. That slice is real but small. Say "receipts are solved, chasing isn’t", or a judge will say "Dext already does this".
| **Tool** | **What it already does** | **What CloseCall adds** |
|---|---|---|
| Dext (and Hubdoc, AutoEntry) | Reads receipts and invoices and matches them to the bank feed. Dext lists bank lines with no paperwork and sends a request, but only to its mobile app, with no email, and the client can dismiss it | Asks the owner by voice and takes paper in the Shoebox or on a one-time QR page, with no app or sign-in. Ranks the asks by what blocks the close |
| Xero and QuickBooks | Smart capture inside the ledger: the app, email forwarding or upload, then matching. Xero’s own page describes no chasing | Works at the counter, not in the ledger, and hands the accountant only the lines that need judgement, with the evidence |
| Pleo, Capital on Tap, Tide | Built for spend inside their own product. Pleo and Capital on Tap remind their own users by push or email; Tide matches uploads to its own card lines | Any bank line and any card, plus cash and direct debits: one list for the whole month |
| Alfrd | Writes the entry from the evidence, or asks the owner when the evidence won’t carry it | The answering half: the owner’s reply arrives with proof and clears Alfrd’s ask. Built on Alfrd, not against it |

**Why the niche is real:**
- **The tools exist, but owners don’t use them.** 39% of UK practices use no receipt-capture tool, and seven in ten of their Making Tax Digital clients use no bookkeeping software (the Bright survey above). The gap is getting the paper out of the owner, not reading it.
- **The leading tool’s own request stops at its app.** Dext’s request for missing paperwork reaches only people signed in to its mobile app, and they can dismiss it.
- **Alfrd already asks.** Its site says it asks when the evidence won’t carry an entry. The answer path for a shop at the counter is the part nobody showed.
- **What I couldn’t find:** a UK figure for hours spent chasing receipts. Sage’s June 2026 study of 1,000 UK accountants names "the chasing" as hidden work but gives no number, so don’t claim one on screen.
**When to switch at 10 am.** Take "Where did my money go this month" instead if the brief names it, if Alfrd’s data has no bank lines missing documents, or if an Alfrd person says at check-in that their product already gets receipts back from owners. Then VAT, FX and late payment, as in the table above. The spine, the Shoebox and the router stay the same.
**How the narrow niche ties to each judge’s work:**
- **Sammi (Alfrd):** Alfrd asks when the evidence won’t carry an entry; CloseCall is how the answer comes back.
- **Peter (accounts prep at Saffery):** accounts prep waits on the client’s paperwork; this cuts the chase to the lines that block the close.
- **Hari (production AI at McKinsey):** rules match what rules can, a model only reads the paper, and a person decides the judgement calls.
- **Sunjana (data and AI at Wise):** every match is ground truth an auditor can replay, and the unclear ones go to a person.
- **Alexander (privacy at Meta, onboarding and KYC before):** nothing is booked without evidence, and the names and card digits on a receipt stay on our server.
- **Louis (Cognition):** Devin wrote the checks that find the unmatched lines and the tests that prove each match.
- **Stephen (Superteam UK):** a sole trader hears their own books in plain English, receipts attached.
## Story drop-in: what changes in the master plan
The story stays Mairi's: a Stirling bakery owner with a shoebox of receipts under the counter, whose month can't close because [N] bank lines have nothing behind them. The pitch line keeps Alfrd at the centre: **"Alfrd writes the entry or asks. We built the asking, and the answering. The Shoebox is how a shop answers."**
These lines in the master plan still tell the late-payment story or clash with Pansh's newest direction. Swap each one.
| Master plan section | Replace | With |
|---|---|---|
| The real problem: score table and "why it wins" | The 18/21 table and its per-judge notes | The scores and judge table in this doc (15/21, checked sources) |
| The real problem: why it's real | The Vena close statistic as the lead | The Making Tax Digital and Bright figures in this doc; keep Vena as a second line |
| The judges: tone rule | "Address a judge by name only in the live Q&A moment and the closing" | Every judge gets an on-screen name tag at their moment; two names are spoken (Peter at the start, Sammi at the close) |
| Video 0:00–0:08 | The overdue-invoices answer | The Shoebox cold open (video section below) |
| Video 0:08–0:22 | "Late payment shuts 38 UK businesses a day…" | "Since April, 860,000 sole traders have had to keep digital records. 55% of accountancy practices still type in paper by hand." |
| Video 0:45–1:00 | Slack card with a drafted payment reminder | Slack card: "1 payment has no receipt. Decide?" with the evidence it does have |
| Video 1:00–1:30 | "Will the hotel pay this week?" and the hotel's payment dates | "Why is my bank lower when I made a profit?" then the honest no: "Can I afford a second oven?" |
| Live voice moment: question card | "Who still owes me money?" | "Which payments still need a receipt?" |
| Live voice moment: the refusal prompt | "Will the hotel pay this week?" | "Can I afford a second oven?" |
| Hardware | The six-idea table | The Shoebox section in this doc |
| Adapting at 10:00: hardware column | Counter puck, Snap the receipt, Cash light, Approve button | The Shoebox on every row with documents; the counter puck only if the data has none (build day section below) |

## Hardware: the Shoebox
The Shoebox is CloseCall's receipt reader: a cardboard box with an iPhone fixed above it as a camera, wired into the same matching code as the close. It is part of the product, not a prop, because a receipt dropped in becomes the evidence on a bank line, and the ask clears only when the match is proven to the penny.
### How it works
- The close lists every bank line with no evidence as an ask: "[£X] at [payee] on [date]: have you got the receipt?"
- Mairi drops the paper receipt into the box. Pansh's iPhone, face-down over the box, is the Mac's webcam through Continuity Camera, so the founder view in the browser sees inside the box.
- The capture panel watches for movement. When the picture holds still for about a second, it takes one photo. A space-bar press also snaps, as a backup.
- POST /receipt sends the photo to Claude's vision model on Rob's existing key. It returns only merchant, date, total and VAT as text; code turns the total into pence.
- Code does the match: same pence, date within 3 days, payee name close. One match clears the ask. No match, or two, goes to the accountant in Slack with the photo, and nothing is guessed. If the total is hard to read, it asks: "I read [£14.20]. Is that right?"
- The photo is kept exactly as captured and attached to the line as its evidence, with its hash in the audit log, as Alfrd keeps documents "exactly as found". Names and card digits are masked before anything reaches the voice agent.
- The founder view flies the receipt into its line, the line turns green, the counter ticks down, and the voice says "Got it, that's the [£X] from [payee]. [N−1] to go."
### Parts: nothing to buy
| Part | Where it comes from | Note |
|---|---|---|
| Pansh's iPhone | Already owned | The camera. Continuity Camera needs iPhone XR or later on iOS 16+, a Mac on macOS Ventura 13+, the same Apple Account with two-factor on both, and Wi-Fi and Bluetooth on; a USB cable works too ([Apple](https://support.apple.com/102546)) |
| The Mac that runs the founder view | Pansh's Mac | If Rob's laptop presents instead, Rob's own iPhone pairs with it under the same rule |
| A cardboard box, shoe-box size or bigger | Any free box: ask the hostel desk or the venue's recycling for one | No box? Two stacks of books with the phone bridged across them works the same |
| Something to hold the phone | A slot cut in the lid, rubber bands, or tape borrowed from a desk | Borrow, don't buy |
| Three or four paper receipts | Handwritten between 10:30 and 11:30 am by Pansh from real bank lines in Alfrd's data, or printed if the venue has a free printer | Handwritten supplier notes are normal for a small bakery. If asked, say they're recreated from Alfrd's data |
| Rob's phone | Already owned | The accountant's Slack phone |

The only running cost is one Claude API call per receipt on Rob's existing credit, about a penny or less each by my estimate. If the organisers allow it, Gemini in AI Studio (free) can read receipts instead, which also aims at the Google prize.
### Why the Shoebox and not the other ideas
- **Counter puck** (phone in a stand): it adds no new ability, so it stays only as the fallback.
- **Snap the receipt** by hand: same tech, but a phone in a hand isn't a device on a counter.
- **Approve button, cash light, printer**: the first repeats the Slack tap, the second needs a forecast CloseCall refuses to make, and the third needs a printer you don't have.
- **Raspberry Pi, NFC or card readers**: each needs a purchase.
### If something fails
- **Continuity Camera won't connect:** use the USB cable. Still failing: the capture panel takes a photo file instead (AirDrop it from the iPhone), same endpoint, same animation.
- **Glare or dark box:** leave one side of the box open toward the room light, and write receipts in dark pen, block capitals.
- **The data has no receipts or invoices at all:** the Shoebox becomes the counter puck, the phone in a stand as the voice device (15 minutes).
### CAD models, and making each part without a printer
Every part is drawn in OpenSCAD and saved in the [Shoebox CAD](https://drive.google.com/drive/folders/1OA27oZH6wXX_Aiu4A339Sk-rpZIV1cGY) folder on Drive: the source file, an STL to print later if you ever want to, a render, and a drawing with every dimension. The [Shoebox build sheet](https://drive.google.com/file/d/1EG6HSaDYPs9_EGSVGh_PXu2XXunf8H5N/view?usp=drivesdk) puts the cut list and all the drawings in one PDF to open on a phone while you cut. Nothing needs a printer: every part is cardboard, paper and tape. Sizes in mm.
| Part | Size | How to make it without a printer |
|---|---|---|
| Body and lid | 330 × 210 × 120, 3 mm card | Any box near that size. In the lid, cut a 50 × 74 camera window centred 185 from the front end, and an 18 × 140 receipt slot centred 135 from the front. In each long wall, cut a 160 × 55 light window and tape plain paper over it to soften the light |
| Phone cradle | 160 × 85 | Two or three layers of card with a phone-shaped hole, taped round the camera window, so the iPhone lies screen up with its lens over the window |
| Receipt platen | 180 × 130 | White paper or card taped to the floor under the window; mark a corner in pen where receipts should land |
| Slot bezel | 40 × 162 | A strip of card folded over the slot's edges and taped, so receipts slide in without snagging |
| Counter stand (fallback only) | 80 wide, 65° | One 80 mm strip of card folded 95 + 95 + 93 with a 20 mm flap taped shut, and a 14 mm lip on the front so the phone can't slide. Only if the data has no receipts and the Shoebox becomes the counter puck |
| Filming rig | n/a | No stand: Rob's iPhone lies on the table with its camera end past the edge and a book on top, and the Shoebox sits on the floor below, about 70 cm from the lens. The sketch is in the folder |

### Getting the parts in London: what's worth buying
Nothing you must buy. The box, paper, tape, a pen, both iPhones and the Mac do the job. I checked the shops near your route rather than assume, and only one item would actually help the problem.
- **The one buy, only if tonight's test fails:** a small battery LED light, if the inside of the box is still dark or glary after the free fixes (open one side to room light, a second phone's torch through a paper window, or a laptop screen at full brightness as a soft light). Dark or glary photos are what cause misreads, so even light means fewer "Is that right?" questions on stage. It fixes the capture itself; it isn't an extra workflow.
- **Where:** Robert Dyas on Baker Street, across Marylebone Road from the station, open from 9 am on Saturday per its own store page. Its site lists small battery lights from about £3.99 to £9.99; batteries may be extra, and in-store stock isn't shown. It's on the way: the Bakerloo line one stop past Regent's Park to Baker Street, so leave about 8:30, shop at 9:00 and reach the venue about 9:30 (my estimate).
- **Not worth it:** the Argos phone tripod with a clicker (£8.99) isn't stocked at the nearest Argos, and the table-edge rig films as well for free. Argos push lights (£10.50) are only collectable from 10 am by reservation, which is too late and needs an online step. A receipt printer, a Raspberry Pi or a card reader would add a workflow without helping the problem.
- **Pansh pays in the shop himself;** nothing is ordered online.
## How CloseCall picks its model for each task
The rule is simple enough to say on stage: **no model where code will do, then the smallest model that passes the checks, and a bigger one only when a check fails.** The router is code, a lookup table plus checks, not a model choosing a model, so it is instant, free and easy to explain. Every call shows its choice on screen as a chip, for example "Haiku 5.5 · low effort · read receipt · 1.1 s · 0.03p".
| Task | Runs on | Effort | Why this one | Moves up when |
|---|---|---|---|---|
| Sums, VAT, pence, dates, matching | Code, no model | n/a | Must be exact and testable: "rules where rules work" | Never. A wrong sum is a bug to fix, not a model to upgrade |
| Read a document in the Shoebox | Claude Haiku 5.5 | low | Four fields from one photo; fast enough for the two-second moment; the cheapest | A field is missing, the total is unclear, or no bank line has that total: one re-read on Sonnet 5.5, then ask the owner |
| Sort an unproven line: owner or accountant, and which category | Claude Haiku 5.5 | low | Short classification | Low confidence: Sonnet 5.5 |
| The founder's voice question (/ask) | Claude Sonnet 5.5 | low | Picks which rows answer the question, quickly enough for voice; never does the arithmetic | The question needs several steps, or the cited rows don't support the draft answer: Opus 5.5, while the voice says "One moment, checking the bank lines" |
| The write-up an accountant signs off on (why a line is an exception, what evidence exists) | Claude Opus 5.5 | high | Careful words on a judgement call | n/a |
| A judge's "why" question about the code (live Q&A) | Sonnet 5.5, or Opus 5.5 for "why did you build it this way" | medium / high | Speed for "where", depth for "why" | n/a |

Two decisions are deliberately not left to any model. **Refuse or answer** is a code rule: if an answer can't cite at least one source row, it isn't spoken, and the voice says what data it would need instead. **Spend** is a code rule too: each close has a cost cap, and when it's reached the router stops moving up and hands the item to a person.
What Rob writes in SPEC at 10:20 (model ids from Anthropic's current list; effort goes in output_config):
ROUTES = {    "read_document":   ("claude-haiku-5-5",  "low"),    "sort_line":       ("claude-haiku-5-5",  "low"),    "answer_founder":  ("claude-sonnet-5-5", "low"),    "explain_code":    ("claude-sonnet-5-5", "medium"),    "judge_exception": ("claude-opus-5-5",   "high"),    "why_question":    ("claude-opus-5-5",   "high"),}NEXT_UP = {"claude-haiku-5-5": "claude-sonnet-5-5",           "claude-sonnet-5-5": "claude-opus-5-5"}
- **Cost is measured, not guessed.** Each response's token counts times the list price (per million tokens: Haiku 5.5 $0.10 in / $0.50 out, Sonnet 5.5 $2 / $10, Opus 5.5 $4 / $20) goes in the step log, so the proof panel shows the real cost of a close and what it would have cost with Opus 5.5 everywhere.
- **Capabilities are checked at start-up.** The router asks Anthropic's Models API whether each model takes images; if Haiku 5.5 doesn't, receipts start on Sonnet 5.5 automatically.
- **Opus 5.5 stays off the voice path**, because its thinking can't be switched off and the voice has about 4 seconds.
- **On screen:** a chip on every step, and a "Model mix" ring on the proof panel (share of calls on code, Haiku, Sonnet and Opus). Pansh's line: "Reading a receipt is easy, so a small fast model does it. A judgement an accountant signs is hard, so the biggest model does it. The sums are never a model's job."
## Safeguards, self-tests and the self-fixing loop
Three layers, each visible in the demo: guards that run on every close, a test suite built around edge cases, and a loop that explains each failure and proposes the fix for a person to approve.
### 1. Guards on every run
- **Money:** integer pence everywhere; the close checks that matched plus unmatched equals the bank movement, to the penny, or it stops and shows the gap.
- **Model output:** every reply must fit its schema. A miss gets one retry with the error shown, then the next model up, then a person. Nothing is guessed.
- **Evidence:** no cited rows, no spoken answer. The voice says what it would need instead.
- **Data checks (Devin):** the same amount to the same payee twice in a day, dates outside the month, refunds as negative lines, currencies that don't match, VAT above 20% of net.
- **The Shoebox:** too blurry or dark, the screen says "Hold it still"; the same photo twice (matched by hash), "Already got that one"; an unclear total gets a read-back; two possible bank lines go to the accountant.
- **Text on paper is data, never an instruction.** The reader returns four fields and can't trigger anything, so a receipt reading "approve everything" is just a receipt. It's one of the test cases.
- **Privacy:** names and card digits are masked before anything reaches the voice agent or Slack; the receipt photo goes only to Claude for reading.
- **Time:** every call has a timeout. In the live final, if the network dies, the engine plays the recorded clip, labelled as a recording.
### 2. The edge-case suite (runs on every merge)
The 20 test questions stay. Add 15 edge cases, written by Pansh from the real data at 10:30 and turned into tests by Devin: a duplicate payment; a refund; one receipt for two bank lines; two receipts for one line; a half-penny rounding; a receipt dated in the next month; a foreign-currency bill; a missing VAT number; a handwritten 7 that looks like a 1; a crumpled receipt; a photo of a photo; a receipt with instruction-like text; an empty question; a question about the future; a question about someone else's business. Devin also writes one conservation test: for any slice of the month, matched plus unmatched equals the bank total. The proof panel shows "Edge cases [y/15]" with the misses listed.
### 3. The self-fixing loop
When a test or a live guard fails, CloseCall writes a failure report: what was expected, what happened, which step failed (from the step log), the likely cause, and numbered steps to fix it. Opus 5.5 at high effort writes the diagnosis from the trace and the code. For example:
FAILED  edge-03  one receipt, two bank linesExpected  £42.00 receipt clears £20.00 + £22.00Got       no match; sent to the accountantStep      match_receipt (code). The read was right: Haiku 5.5, 4/4 fieldsCause     the match rule tries one bank line per receiptFix       1. let match_receipt try pairs of lines, same payee, within 3 days          2. keep edge-03 in the suite          3. re-run all 35 cases; no other result may changeWho       Claude Code proposes the patch on a branch; Rob merges only on all green
Then the loop: the report goes to Claude Code (or Devin) as the task, the patch lands on its own branch, the whole suite runs, and Rob merges only if every test is green and nothing else changed. Each fixed failure stays as a test, so the suite grows through the day; the proof panel shows "Broke today: [6]. Now tests: [6]."
**It also learns from the accountant, safely.** When the accountant decides an exception in Slack ("the £12 at the cash and carry is cleaning supplies"), CloseCall suggests a rule for next month. The rule applies only after the accountant accepts it, as Alfrd's "a person approves". Nothing changes its own rules unattended.
## The voice board assistant: say it, it drafts, a person approves
Pansh’s idea, an external board assistant: an ElevenLabs voice that listens, works out what to do and does it. It goes as far as a draft. Before anything posts or sends, n8n puts the draft in front of a person and waits for Approve. That is Alfrd’s own rule: a person approves each entry before it posts.
### One spoken ask, end to end
Keep it to one ask so it fits the 2-minute video and the live final: “Find this month’s missing receipts and chase them.” If the brief picks another problem, swap the ask at 10:20 am (for late payment: “Chase everyone who still owes us money this month”).
- **Listen:** the ElevenLabs agent hears the ask through the laptop mic, and the voice panel shows the live transcript.
- **Understand:** the agent calls a webhook tool (an API call it makes mid-conversation) on the backend’s action endpoint, with the intent and the month.
- **Find, in code:** the backend lists the bank lines with no receipt that month, in pence, each with its evidence id. No model does the maths.
- **Draft:** one chaser per missing receipt (the payment, date, amount and what to send back), from the smallest model that passes the checks.
- **Hold:** n8n’s Slack node, Send and Wait for Response with the Approval type, posts the drafts, and the workflow waits until a person presses Approve or Decline.
- **Act only after Approve:** n8n sends the chasers (in the demo, to our own test inbox or channel) and logs the decision. Decline sends nothing and logs why.
- **Report back by voice:** “[Three] payments this month have no receipt, [£x] in total. The chasers are waiting for your approval in Slack.”
### Who builds which part
- **Devin, integrations/:** the ElevenLabs agent with its webhook tool, and the n8n workflow with the Slack approval step, on dry-run mocks first and live once the keys work.
- **Rob, backend/:** the action endpoint: intent in, missing receipts and drafted chasers out. It never posts or sends.
- **Pansh, frontend/:** the voice panel: waveform, live transcript, the drafted chasers sliding in, and a green tick when Slack comes back approved.
### Rules and fallbacks
- **Approve first:** the voice can draft but never send; only a person’s tap in Slack sends.
- **Asks when unsure:** if the month or the supplier is unclear, it asks back instead of guessing, as Alfrd does.
- **Public n8n:** Slack’s approval buttons call n8n back over public HTTPS, so run the workflow on the event’s n8n Cloud credit, not on a laptop.
- **Fallback:** if the mic or ElevenLabs fails, type the same ask; everything after it is the same.
- **In the video:** this beat replaces 0:52 to 1:22 of the second-by-second table: the spoken ask, the drafts, the Approve tap on the phone and the voice reply, with ElevenLabs and n8n named on screen.
## The 2-minute video, second by second
The video is round one: it decides whether we reach the final, so it has to win with nobody in the room. It opens on paper dropping into a box and never shows a still screen for more than three seconds. Every judge gets a name tag at the moment CloseCall solves their problem; two names are spoken. Bracketed words come from Alfrd's data and the 10:00 pick. Aim for 1:55.
| Time | On screen and the animation | Audio | Tag on screen | Prize it feeds |
|---|---|---|---|---|
| 0:00–0:06 | Top-down shot of the Shoebox; the ask sits on screen: "[£42.00] at [Bakers' Supplies] on [3 Oct]: have you got the receipt?" A hand drops a crumpled receipt in. A scan line sweeps it, the four fields type out one by one, the receipt flies into its bank line, the line turns green and the counter drops [7 → 6]. Router chip: "Haiku 5.5 · low · 1.1 s" | Paper drop, then the ElevenLabs voice: "Got it, that's the [£42] from [Bakers' Supplies]. [Six] to go." | Sammi: "Alfrd asks. This is the answer arriving." | ElevenLabs, Alfrd bounty |
| 0:06–0:18 | "Stirling, Scotland." Your own high-street shot, then two numbers count up on screen: "860,000 sole traders went digital in April" and "55% of accountancy practices still type in paper by hand" | Pansh: "We're Pansh and Rob, two Americans studying in Stirling, Scotland. Peter, if you've ever prepped a set of accounts, you know it starts with a shoebox like this." | Peter: "the paper your accounts prep starts with, read in two seconds" | Cognition track |
| 0:18–0:38 | Alfrd's files fly into the n8n canvas and its nodes light up in order. The founder view fills with bank lines that tick green as they match, with a pence counter running; [N] turn amber, each with a reason chip. Chips flash "code · matching · 0 tokens" | Pansh: "CloseCall closes the month in code, to the penny. A model only reads paper. Where it can't prove a line, it stops and asks." | Hari: "the model reads the receipt; code does the maths, in pence". Then Louis: "Devin wrote the checks that found these" | n8n, Cognition track |
| 0:38–0:52 | Two more receipts dropped at double speed; lines flip green. One reads wrong: an amber card asks "I read [£14.20]. Is that right?" and a tap fixes it. Each match writes an audit line that types out with its hash. The last line with no paper flies off screen to a phone | Pansh: "Mairi answers by dropping paper in a box. Whatever nobody can prove goes to her accountant." | Sunjana: "every match leaves a line an auditor can replay" | Cognition track |
| 0:52–1:02 | Phone close-up: Slack "1 payment has no receipt. Decide?" with the evidence it has. Thumb taps Approve; on the laptop the audit line appears. Names on the card blur to blocks as it's sent | Pansh: "Her accountant decides from a phone. Every decision is logged, and names never leave our server." | Alexander: "names masked before any AI; [£cost] a close" | n8n |
| 1:02–1:22 | Waveform and live transcript. "Why is my bank lower when I made a profit?" The answer comes with its rows lighting up. Then "Can I afford a second oven?" and the honest no, with a "needs: [3 months of takings]" chip | The real captured conversation, captioned | Stephen: "her own books, in plain English, receipts attached" | ElevenLabs, Best Overall |
| 1:22–1:34 | The process beat: a failure report card slides in ("FAILED edge-03 · one receipt, two lines"), the diagnosis types, a patch lands, the suite runs red to green. A strip shows [6] failures from today with times, each now a test | Pansh: "Things broke today. Every failure writes its own diagnosis, and every fix becomes a test. Devin fixed [two] of them." | Louis's tag returns: "Devin's branch: [N] checks, [2] fixes" | Cognition track |
| 1:34–1:50 | Proof panel builds in: test questions [x/20] bar fills; edge cases [y/15]; receipts read [z/z]; the Model mix ring spins up; cost per close [£c] beside "all-Opus: [£d]"; "names masked before any AI call" | Pansh: "We don't ask you to trust it. Twenty questions, fifteen edge cases, the misses shown, and the smallest model that can do each job." | Hari's tag returns: "[x/20], misses shown" | Best Overall, Cognition track |
| 1:50–1:57 | Back to the Shoebox; the lid closes; last frame: "CloseCall. Built in a day, from Stirling, on Alfrd's data." | Pansh: "Sammi, Alfrd asks the question. We built how a shop answers." | Sammi | Alfrd bounty |

### Making the animations
- **One motion language.** Antigravity builds the founder view with CSS transitions or the free, open-source Motion library: lines slide in, matched lines flash green and settle, amber lines pulse once, counters count, chips fade in beside the step they describe.
- **The receipt flight** is the signature move: the photo shrinks from the camera panel and travels to its bank line in about 0.6 seconds, then the line turns green. Use it every time, so the judges learn it by the third receipt.
- **Name tags** are lower thirds: slide in from the left, hold 2.5 seconds, same font and colour every time: "Name · what this solves for them". Add them in iMovie as titles, or build them into the founder view behind a key press, so the live final has them too.
- **Two cameras.** The iPhone in the box feeds the app; Rob's phone films the box from above for the hand shots. Cut between them in iMovie, picture-in-picture for the receipt flight.
- **Sound:** a paper drop, a soft tick per green line, and the voice. Use iMovie's built-in sound effects or record your own; no music you don't own.
- **Captions** burned in for every line, because judges may watch with the sound off.
Swap the bracketed words to the 10:00 pick: for VAT, the hero ask becomes "[£8.40] VAT on [Bakers' Supplies]: is there a VAT invoice?"; for FX, "[€180] to [Moulin Bleu] cost [£157.12] including [£3.40] in conversion"; for late payment, a remittance slip clears an open invoice.
### The video tool: Remotion, with Cap as the backup
Pick Remotion. It makes video from React code, so Claude Code or Antigravity can rebuild CloseCall’s own screens as animated scenes (the receipt flight, lines flipping green, counters, the proof panel) with spring easing, and drop the Shoebox footage and screen recordings inside them. Remotion’s official Agent Skills let Claude Code write the scenes from a plain prompt, which is what makes a 2:15 to 3 pm edit realistic. It is free for individuals and teams of up to three people, which covers us. Strictly, it is source-available under its own licence rather than an OSI open-source licence. Rendering runs on the laptop and costs nothing.
What past teams used: hackathon teams publish Remotion demo videos in their repos, for example Sparkflow’s 1 minute 48 second video for the Meta Global AI Developer Hackathon, built scene by scene against each judging criterion, and WinReach’s demo, rendered from code. Winner announcements on Devpost and organiser blogs rarely name the video tool, so no winner page found confirms the tool behind a winning video. The AI Tinkerers guide says judges score the working demo, not the editing, and the ElevenLabs hackathon guide asks for 1080p and burned-in captions.
Runner-up: Cap, an open-source screen recorder for Mac and Windows. Its Studio Mode zooms in on every click and follows the cursor, adds a background with padding and rounded corners, and captions your voice on the laptop. It is free for personal use. Cap also records the screen at 1:45 pm, so the backup costs nothing extra: if the Remotion render is not done by 2:35 pm, export the Cap recording as it is and submit that.
Also looked at: Motion Canvas and Revideo (animation in code, but slower to start than Remotion with its Claude Code skills), Manim (made for maths explainers), Slidev and reveal.js (animated slides, not video) and Screen Studio (auto-zoom like Cap, but paid and Mac only).
Set it up in the background from 10:30 am:
- **Make the project:** in a new folder, run npx create-video@latest --skills and choose the Blank template (listed at remotion.dev/templates). This installs Remotion’s Agent Skills for Claude Code. npm run dev opens Remotion Studio for the preview.
- **Prompt Claude Code in that folder:** “Make a 1920x1080, 30 fps, 1 minute 55 second video for CloseCall with the scenes below. Rebuild our screens as React components in our colours and fonts. Use bracketed placeholder numbers, burned-in captions, and a slot in each scene for a screen recording.” Then ask for one change at a time in Studio.
- **At 2:15 pm:** put the Cap recordings and Shoebox clips in the project’s public folder, swap the bracketed numbers for real ones, and check every number against the data.
- **Render:** the Render button in Studio, or npx remotion render. Upload the MP4 unlisted to YouTube (or Loom) and submit by 2:40 pm.
Scene by scene (the words stay in the second-by-second table above):
- **0:00 to 0:06:** the Shoebox clip full screen; the ask types itself on; the receipt flight lands the photo on its bank line, which turns green.
- **0:06 to 0:18:** Stirling footage; two numbers count up; a slot for the judge clip with its lower-third name tag.
- **0:18 to 0:38:** the n8n canvas recording with each node lighting up in order (Cap’s zoom follows the clicks); a pence counter runs to the penny.
- **0:38 to 0:52:** two more receipts at double speed; lines flip green; one amber line pulses once.
- **0:52 to 1:22:** the voice board assistant: waveform and live transcript of the spoken ask, drafted chasers sliding in, the phone close-up of Slack’s Approve, then the voice reply. ElevenLabs and n8n labels on screen.
- **1:22 to 1:34:** the failure report card slides in, then its fix.
- **1:34 to 1:50:** the proof panel: the [x/20] bar fills and the edge cases tick off.
- **1:50 to 1:57:** the Shoebox lid closes on the end card from the table.
### A judge in the video: a short interview clip
A few seconds of a judge describing the problem in their own words is the strongest proof the problem is real. Done badly, it reads as lobbying the people who score you. So the clip is about the problem, never about CloseCall, and it happens only with the organisers' OK.
- **Ask first, at 9:30.** "Are any judges on site during the build, and is it OK to film a 30-second answer from one about the problem, not our product, for our video?" Only a clear yes counts. If they hesitate, go to the fallback.
- **Who:** Sammi (Alfrd's CEO, so likely on site all day) or Peter (accounts prep is his own work) fit the missing receipt best; Louis is listed as an event host, so may be around too. Any judge the organisers point you to is fine. Don't chase anyone who's busy, and stop at the first no.
- **When:** the first free five minutes between 10:30 am and 1:30 pm, Pansh asking and Rob's phone filming. Best right after Merge 1 at 11:30 or in the 12:35 call slot. Hard stop at 1:30 pm, so it can be cut in while filming after the 1:30 pm freeze.
- **The questions.** Swap the bracketed words at 10:20 for the problem you picked; ask two, keep the best answer.
  - "In one sentence, what happens to a [month-end close] when a [payment has no receipt behind it]?"
  - "When software can't prove a [bank line], what should it do?"
  - "Who should make that judgement call: the owner, the accountant, or the software?"
- **Never ask** what they think of CloseCall, whether they'd use it, or anything personal, and don't demo the product to them in the same conversation. Their words go in as the problem, never captioned as an endorsement.
- **Consent:** before filming, say what it's for: "It goes in our 2-minute video on BuilderBase, which the judges watch, and may play on the big screen in the final." Record only after a yes, then ask once more on camera: "Happy for us to use this in our demo?" Offer to show them the cut before 2:30 pm. Film only them, with no other team's screen, badge or laptop behind them. Caption their name and role only as they give it. If they decline, or ask later for it to come out, take it out.
- **Where it goes:** 4 to 6 seconds at 0:12–0:18, over the high-street shot, captioned "The problem, in [name]'s words", with the two count-up numbers still on screen. If it's Peter, the clip replaces Pansh's spoken line to Peter, which keeps the video under 2:00. Don't replay it in the live final; the live judge moment does that job there.
- **The lobbying risk, plainly:** a judge in a video they then score could look like buying favour, and the other judges may discount it. Asking the organisers first, asking about the problem rather than the product, and using only a few seconds keeps it fair. If the organisers say no, don't film a judge at all.
- **Fallback, in order:** (1) an Alfrd mentor or staff member who isn't judging, same questions and consent; one conversation can also give the feedback quote below. (2) One line of public words about the problem on a credited card, never a personal story: Alfrd's own "where the evidence will not carry one, it asks you instead" fits the opener. (3) Cut the slot; the video already works without it.
## How CloseCall stands apart from the other teams
Most teams in a finance-agent track will likely show a chat box over a spreadsheet, a dashboard of spending categories, or a payment that moves (prediction). CloseCall is built to be the one that can't be mistaken for those:
- **Paper goes in, proof comes out.** A physical device in the loop, built from a box and a phone. No other team is likely to bring hardware to a finance track.
- **It says no.** The refusal is a featured moment, not a bug that slipped through.
- **Every answer shows its rows,** and the maths is code, so a judge can check it on the spot.
- **It shows what broke.** Real failures from the day, each with its diagnosis and its test. Most demos hide those.
- **It picks its own model per job,** and shows the choice, the time and the cost on every step.
- **Two people stay in charge, each where they already are:** the owner at the counter and by voice, the accountant in Slack.
- **It builds on Alfrd instead of competing with it.** The pitch is Alfrd's own sentence, "it asks you instead", made physical.
- **The live final is interactive:** a judge drops a receipt, asks a question, and can ask how the code works and see the real code.
**Against the existing tools, not just other teams:** Dext, Xero and QuickBooks already read and match receipts. CloseCall starts where they stop: the lines still open at month-end, an owner who won’t open an app, and an accountant who should only see the judgement calls. The full comparison is under Competitors, above.
Avoid: a logo slide of sponsors, reading out every judge's name, any "AI magic" with no proof on screen, and anything made up presented as real (Mairi is an open composite, and the receipts are recreated from Alfrd's data).
### Ranked: what will make you stand out most
In order of impact for the time it costs. The first four are cheap, and they're what judges remember.
- **A judge's own receipt, live.** In the final, a judge drops a receipt into the Shoebox and, if there's time, scans a QR code to upload one from their own phone. Show the honest path too: no match, so it goes to the accountant. The QR page only uploads, uses a one-time code in its link, needs a public link (a free tunnel), never shows the founder view, and deletes uploads after the demo.
- **Alfrd's own people try it on the day.** Ask an Alfrd mentor at 9:30 for five minutes around 12:40 pm. A real reaction from the company whose track you're in is the strongest proof you can get.
- **Real users the same day,** with one quote and an hours-saved number (Real users on the day, below).
- **The build story and the opener.** "Two Americans studying in Stirling, Scotland" in the first line, and what you actually did: CAD drawings last night, the box built from them, and the shop run only if it happened.
- **A judge on camera about the problem** (above), only with the organisers' OK.
- **Your own trip receipts as the reader's stress test.** The train, hostel and breakfast receipts are real paper, creased and faded: "read [z/z] real receipts". The ledger itself stays Alfrd's data.
- **It fixes itself, where that's true.** A misread becomes the "Is that right?" read-back on stage; a real failure from the build shows as its report card; a crash means the B key plays the video. Don't try to fix code live in two minutes.
- **A Wise FX moment,** only if the data has a foreign-currency payment: the fee and the rate on that line.
- **ElevenLabs and n8n doing real work,** not bolted on for a prize: the voice confirms each receipt and answers with proof; n8n runs the close and the Slack approval.
- **Ready to plug into Alfrd:** /receipt, a README in Alfrd's own terms, and the audit export, so the Alfrd bounty has something to take away.
**The build-story beat, only as it happened.** Say it at the start of the process beat (1:22) and once in the live final as you hand a judge the receipt.
- If you bought the light and it helped: "Our first test inside the box was too dark to read, so we stopped at a hardware shop on Baker Street this morning: a £[x] light, and the reader went from [a] to [b] out of [n]." Measure [a] and [b] before you say them.
- If not (the default): "We drew it in CAD last night and built it from a free cardboard box and two phones. Total hardware cost: zero."
**When something really breaks, show it.** Keep the report card and the fix of any real failure from the day; it goes in the process beat as it happened, never staged.
**The spoken question.** In the video, a person (Rob, a mentor or a user) asks CloseCall the question out loud, recorded at 2 pm. In the live final, a judge asks it out loud, as in The live final below.
## Real users on the day: feedback calls and a walk-in
One honest reaction from someone who does this work beats any number you could invent. Line up calls tonight and try one walk-in tomorrow. Outsiders try the product and never touch the code. No rules on outside help are published, so ask the organisers at 9:30 whether user feedback during the build is fine.
**Who fits best, in order:**
- An Alfrd mentor at the venue: no notice needed. Ask at 9:30 for five minutes around 12:40 pm.
- A bookkeeper or accountant at a small firm: the person who chases the missing receipts.
- A small-business owner: the person who loses them.
- Someone who approves expenses at work. Rob's mum fits if her work touches expenses or bookkeeping.
**Send tonight,** from your own phones, edited as you like:
Rob and I are at a finance hackathon in London tomorrow, building a tool that catches missing receipts before month-end by matching them to card transactions automatically. Could you spare 10 minutes on a video call tomorrow between 12 and 1 pm to try it and tell us honestly whether it would save you time? If you're happy for us to quote you in our 2-minute demo, by name or anonymously, just say which.
**The walk-in (Pansh, 1:00 to 1:25 pm).** All within a few minutes' walk of the venue; exact pins are on a map in the chat. Saturday hours come from Google's listings, so they may differ on the day.
- **Kasa Cafe:** on the venue's own street, 10 am to 4 pm; women-owned.
- **Archetype Coffee:** a few minutes south, 10 am to 4 pm; reviews mention the owner is often in.
- **Attendant Coffee Roasters:** a few minutes south, 9 am to 4 pm; small and busy, so pick a quiet moment.
- **Braant Accountants:** about ten minutes east, listed 8 am to 6 pm with appointments recommended. A long shot, but exactly the user.
Buy a coffee where you ask: it's a real receipt to test with.
**The 20-second opener:** "Hi, sorry to catch you mid-shift. We're two students at a finance hackathon round the corner, building a tool that matches paper receipts to card payments so small businesses stop losing them. Could I show you a 30-second clip and ask two quick questions? And would it be OK to quote you in our demo, by first name or anonymously?"
**Two questions:** "How do you deal with receipts today, and how often do they go missing?" and "Would this save you time? Roughly how many hours a month?"
**Consent and what to record:**
- Ask before recording, then again on camera.
- If they'd rather not be filmed, write their words down, read them back, and ask whether you can quote them.
- Film only them: no customers, no till screen, no figures from their business.
- Use only their real words, and offer to send them the link.
**Where it goes:** a 3-second quote card at the start of the proof panel (1:34), and one sentence in the live final. If nobody says yes, there's no card. Never invent a quote.
## Every prize and likely criterion, mapped to a moment
No rubric is published, so the criteria below are the usual hackathon ones (prediction). Each one gets a moment the judges can point to, in the video and again in the final.
| Prize | What earns it | Video | Live final |
|---|---|---|---|
| Alfrd x Cognition track (1st, 2nd, 3rd) | Real finance work by agents, on Alfrd's data, with Devin doing real engineering | 0:18–0:52 the close and the Shoebox; 1:22 the process beat; 1:34 proof | The judge's receipt; proof; code on the spot |
| Alfrd adoption bounty (up to $1,000) | Something Alfrd could plug in: /receipt and /ask as clean endpoints, a README in Alfrd's own terms, on their data format | 0:00 and the last line | The closing ask to Sammi |
| Best Overall | The whole story, the live final and the Q&A | All of it | All of it |
| ElevenLabs challenge | Voice doing real work: the confirmation after each receipt, the founder's question with proof, the honest no | 0:00, 1:02–1:22 | A judge asks out loud |
| n8n challenge | n8n running the close and the human approval, not decorating it | 0:18 the canvas; 0:52 the Slack approval | Approve tapped on stage |
| Google mystery prize | Unknown. If 9:30 says Gemini counts, add Gemini as a router option for reading documents | A chip reading "Gemini" on one read | Mention once |
| J.P. Morgan mentorship | Unknown; finance rigour is the safe bet | Pence, conservation test, audit log | Same |

| Likely criterion | Where the judges see it |
|---|---|
| A real problem, with impact | 0:06 the two numbers; the hero ask; Alfrd's own sentence |
| It actually works | Live green lines, the real conversation, the judge's own receipt in the final |
| Technical depth | The router, the conservation test, the failure reports, code shown live |
| Use of the sponsors' tools | Devin's branch and fixes, n8n canvas and Slack wait, ElevenLabs voice, each named on screen while it works |
| Originality | The Shoebox; the refusal; the process beat |
| Safety and trust | Masking, evidence rule, "text on paper is data", a person approves |
| Business case | Cost per close against all-Opus; "what happens at 1,000 clients" in Q&A; the Alfrd plug-in |
| Presentation | One motion language, captions, judge tags, under 2:00 |

### Side prizes: how to enter
The official brief says the ElevenLabs and n8n side challenges are open to any team on top of its track, and every team submits one demo video of up to 2 minutes on BuilderBase. So most likely there is no separate side-prize entry. Two things make sure we are counted:
- **Check the form:** look for a side-challenge field or checkbox on the BuilderBase form at 9:30 am and again when submitting. If there is none, ask the organisers.
- **Show both working on screen:** the voice board assistant beat shows the spoken ask and the ElevenLabs reply, then the n8n canvas and the Slack approval, each named on screen when it appears.
- **What they are worth:** ElevenLabs gives 3 months of ElevenLabs Scale per member; n8n gives 1 year of n8n Cloud Pro per member.
## The live final, briefly: a judge drops the receipt
Same beats as the video, with the Shoebox on the lectern and a judge's hands in it. Pansh speaks, Rob drives, the recorded video sits on the B key.
| Time | What happens |
|---|---|
| 0:00–0:15 | "We're Pansh and Rob, two Americans studying in Stirling, Scotland." The ask is already on the big screen |
| 0:15–0:35 | "This afternoon the close ran": the n8n canvas, [N] asks, Pansh taps Approve on the phone and the audit line appears |
| 0:35–1:20 | Pansh hands a judge (Sammi or Peter first) one of the receipts and asks them to drop it in. The line turns green, the voice confirms. The same judge then asks the voice a question from the card, and one it can't know, and hears the honest no |
| 1:20–1:40 | Proof panel and Model mix: "[x/20], [y/15], [£c] a close, and here's what broke today" |
| 1:40–2:00 | "Sammi, Alfrd asks the question. We built how a shop answers." |
| Q&A, 1:00 | Answer with that judge's line, then the proof; for code questions, the C key (next section) |

Fallbacks: camera fails, drop the receipt anyway and press the space bar to use the AirDropped photo; voice fails, "Same engine, let's type it"; everything fails, B plays the video. At 1:20 on the face-down timer, go straight to proof.
## Explaining the code live in Q&A
When a judge asks "how does it do that?", the answer should be the real code on the big screen within about 10 seconds, explained in two sentences, with the test that proves it. This extends the NVIDIA engine, whose Q key already builds a cited answer slide.
**The C key (code).** Rob types or says the question. The engine searches the repo as it stands at the final commit, on the laptop itself, so it needs no internet for the search. The best-matching functions, with file names and line numbers, go to the router (Sonnet 5.5 for "where" and "how", Opus 5.5 for "why did you build it this way"). The slide shows:
- the snippet, with the lines that answer the question highlighted;
- the file and line numbers, and the commit hash, so it is plainly our code;
- two plain-English sentences, written only from the snippet shown; if the snippet doesn't answer it, the slide says which file would;
- the test that proves it, and whether it passed in the last run.
**Six prepared cards**, built after the 1:30 pm freeze from the final commit, so the likely questions take one key press:
| Likely question | Card shows |
|---|---|
| "Where's the maths?" | The matching function and the conservation test |
| "How do you stop it inventing numbers?" | The evidence rule: no cited rows, no answer |
| "How does it choose a model?" | The ROUTES table and one escalation from today's log |
| "What did Devin write?" | The ingest/ and integrations/ folders, the merged branch and Devin's fixes |
| "What happens with a bad photo?" | The Shoebox guards and the read-back |
| "How is private data protected?" | The masking function and what the voice agent receives |

**Click a green line for its trace.** In the founder view, any line opens its step log: which model read the paper and how long it took, which rule matched it, who approved it, and the audit hash. It answers "show me" questions without leaving the product.
**The Cognition touch, only if it's free on the day.** DeepWiki's MCP server answers questions about a repo for free, but only public repos; a private repo needs Devin's own MCP with a Devin API key ([Devin docs](https://docs.devin.ai/work-with-devin/deepwiki-mcp)). Our repos stay private by your rule, so use this only if the venue's Devin Max gives API access without a card. Otherwise the local engine does the same job.
Both of you should still be able to answer the six questions without the tool. Rehearse them in the 3:00–4:42 pm gap.
## What went wrong while building it: the process beat
Judges trust a team that shows its mistakes and how it fixed them. The failure reports from the self-fixing loop make this almost free: every report is saved with its time to a build log, so the story of the day writes itself.
- **Keep the log from 10:00.** Each entry: the time, what broke, the diagnosis, the fix, and the test it became. Devin's and Claude Code's fixes are tagged with their names.
- **At 1:30 pm, Pansh picks the best three** for the video's 1:22 beat and for the Q&A answer to "what was hardest?": one about reading paper, one about matching, one about speed or the voice.
- **The likely candidates** (predictions, to be replaced by what actually happens): a handwritten 7 read as a 1, fixed by the read-back; one receipt for two bank lines, fixed in the match rule; the voice too slow when a big model answered, fixed by moving voice to Sonnet 5.5 at low effort, which is also why the router exists.
- **Honesty rule:** only real failures from the day go in the video. If fewer than three happen, show fewer.
- **The README gets the same section,** "What broke and how we fixed it", which also helps the Alfrd bounty: it shows the build is maintainable.
On screen it's one strip of cards with times ("10:52 broke · 11:04 fixed · now a test") that runs red to green, then the line "Broke today: [6]. Now tests: [6]."
## LangGraph ("LaneGraph"): whether it helps
I found no tool called LaneGraph; the closest match to what you described is **LangGraph**, LangChain's library for building agents as graphs. Tell me if you meant something else.
What it does, from its own docs: a StateGraph holds shared state; nodes do the work; conditional edges call a routing function that picks the next step ([graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)); and interrupt() pauses the run at any point to wait for a person, saves its state with a checkpointer and a thread id, then resumes where it stopped ([interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)).
**My recommendation: don't make it the backbone tomorrow.** It fits the idea well ("ask, wait for a person, resume" is exactly an interrupt), but n8n already runs the close and the Slack wait and earns its own prize, and a new framework on a one-day build is risk Rob would carry alone. The router and the loop are a few dozen lines of plain code.
**Use it only if Rob already knows it.** Then the Shoebox path (read, match, ask, wait, resume) can be a five-node graph with a local checkpointer, and its diagram makes a good Q&A slide ("this is the agent's map"). It's open source; skip LangSmith and any sign-up that asks for a card. Decide at 10:20, not later.
## Building it on the code you already have
The organisers confirmed existing repos can be used, so start from working code, not a blank page. I read all four repos; nothing was pushed or changed in any of them.
- **Rob’s starter kit (alfrd-hackathon, checked at commit faafd37, Dec 4, 7:42 pm UTC): the base, and its folders set the split.** It has one folder per AI. .claude/ is Claude Code’s: the backend-builder, frontend-builder, judge-reviewer and scout agents, the /kickoff, /devin-dispatch and /demo-check commands, and a hook that reloads .memory/state.md at every session start. .codex/ is Codex’s: backend, frontend, reviewer and scout roles, with a fast and a deep profile. .devin/playbooks/ is Devin’s: data-pipeline, integration-worker and pr-reviewer. AGENTS.md is the rulebook every agent reads. There’s no Antigravity folder, so Antigravity works from AGENTS.md, docs/UI-DESIGN-SYSTEM.md and templates/fintech-tokens.css. Its rules stay: money as Decimal or whole pence, an audit event on every match (source_id, rule_or_confidence, delta, timestamp, actor), no secrets in git, dry-run mocks for n8n and ElevenLabs, the FinOps colours, and no made-up numbers. Its "no pre-built product code" line in AGENTS.md and SPEC.md is Rob’s own, written before the organisers’ yes, so reword it tonight.
- **nvda-live-pitch (Rob’s NVIDIA engine, checked at main 1441702, Nov 25, unchanged; read only): reuse, don’t rewrite.** budget.ts reserves the worst-case cost, settles to the actual, and stops if the budget file can’t be read. The {{token}} grounding in evidence.ts means the model never writes a number, which is the "maths is code" rule already built. deepgram.ts, deepgramMic.ts and useSpeech.ts give voice input with a Chrome speech fallback. Operator.tsx is an approve-or-reject panel. schema.ts and ai.ts give zod-checked structured output. If backend/ ends up in Python, port the patterns instead of the files. The B, Q and C keys live here too.
- **live-presenter (Rust and Tauri, on hold; checked at e9/main 309aa5a, Dec 3, plus one newer branch): lessons and two scripts.** The branch claude/project-thread-ultctd (f3e6d53, Dec 3, 9:16 pm, not merged) adds scripts/qa-eval.py, a checker with no dependencies that sends a question set to the running app and fails any answer that invents a number, cites nothing, or doesn’t admit missing data, and scripts/selftest.sh, which runs it in one command. Point it at CloseCall’s 20 questions: it is the self-test in Safeguards. Copy the failover too: retry after 400 ms and 1,200 ms, then the next model, then a mock or "ask the person". Its open issue R3 (the audience could reach more than it should over the local network) is the warning for the QR page: upload only, a one-time code, no founder view. Don’t use its recorder (R8: it drops the camera).
- **neon-hydrogen-team (Antigravity plugin, v3.0.0, checked at 74ff808, Dec 4, unchanged): optional, for Pansh’s frontend/ lane only.** Gemini plans and reviews and never edits code; coders write it; a read-only reviewer grades each change; it keeps state, lessons and a playbook, which feeds the build log and the self-fix story. One coder in inherit mode, its hook test run tonight, and kept off backend/.
**Who owns which folder:**
- **backend/ (Rob, Claude Code with the backend-builder agent; Partner A in the kit):** router, pence matching, audit, POST /receipt and /ask, with budget.ts and the evidence tokens ported.
- **frontend/ (Pansh, Antigravity, or Codex’s frontend role; Partner B in the kit):** capture panel, ledger, exception drawer, proof panel, QR upload page, in the kit’s design tokens.
- **ingest/ (Devin, data-pipeline playbook):** Alfrd’s files parsed into Transaction and Invoice records, each with source_file, row_number and raw_hash, plus the conservation test and fixture tests.
- **integrations/ (Devin, integration-worker playbook):** the n8n close, the Slack approval and ElevenLabs voice, on dry-run mocks, with placeholders added to .env.example.
- **The kit’s rules:** each lane in its own worktree (./scripts/worktree.sh create engine makes the branch feat/engine), never on main; rebase on origin/main before each merge; update .memory/state.md at every merge so Claude Code, Codex and Devin see the same state. None of these folders exist yet; /kickoff and the first worktrees make them.
## Build day drop-in
The master plan's branches, merge windows and the 12:30 rule stay. These are the changes.
### SPEC additions (Rob, fixed by 10:20)
SPEC.md section 4, Data Contracts (money in whole pence, never float)Transaction          {id, date, description, amount_pence, currency,                      source_file, row_number, raw_hash}Invoice              {id, kind: receipt | invoice, merchant, date, total_pence,                      vat_pence, vat_number | null, image_ref,                      source_file, raw_hash}ReconciliationMatch  {transaction_id, invoice_id | null,                      status: matched | ask | refused,                      rule_or_confidence, delta_pence}AuditEvent           {source_id, rule_or_confidence, delta, timestamp,                      actor, model, cost_pence}POST /receipt  {image}  -> {invoice, match, reason, model, latency_ms, cost_pence}POST /ask  {question}  -> {answer, source_row_ids, confidence, model, why}failure report  {case_id, expected, got, step, cause, fix_steps[], who}ROUTES and NEXT_UP  (the router table above)SPEC.md section 5, Duo Ownership Split  Partner A  Rob    backend/       Claude Code (backend-builder)  Partner B  Pansh  frontend/      Antigravity, or Codex frontend role  Devin             ingest/        data-pipeline playbook  Devin             integrations/  integration-worker playbook
### Run sheet: from the brief at 10 am to submitted by 2:30 pm
The quick read’s Timeline and tasks for today follows the official schedule (hacking from 10:30 am, lunch at 1 pm, videos due at 3 pm) and wins where the two differ.
| Time | Rob | Pansh | Devin and the background |
|---|---|---|---|
| 8:30 am | Leave the hostel with the box, the receipts envelope and the kit | Same. Stop at the hardware shop on Baker Street at 9 only if last night's light test failed | n/a |
| 9:30 am | Check in; Wi-Fi test; pull alfrd-hackathon and nvda-live-pitch; run scripts/verify-setup.py; keys into a local .env (the kit’s settings already stop agents reading it) | Camera test in the box on the venue Wi-Fi; ask the organisers the 9:30 questions (checklist below); book an Alfrd mentor for about 12:40 | n/a |
| 10:00 am | Read the brief; draft SPEC.md with the shapes above | Run the ten-minute rule; tick what the data holds | n/a |
| 10:10 am | Decide together | Decide together | n/a |
| 10:20 am | /kickoff writes SPEC.md and .memory/state.md. ./scripts/worktree.sh create engine. Claude Code’s backend-builder on backend/: router, pence matching, audit, with budget.ts and the evidence tokens ported | ./scripts/worktree.sh create console. Antigravity (or Codex’s frontend role) on frontend/: capture panel, ledger and exception drawer in the kit’s tokens; swap the bracketed words in the judge-clip questions and the video script | /devin-dispatch twice: data-pipeline on ingest/ (Alfrd’s files, the conservation test) and integration-worker on integrations/ (n8n and ElevenLabs on dry-run mocks) |
| 10:30–11:30 am | Matching and exceptions | 20 test questions, 15 edge cases, 3 or 4 receipts handwritten from real bank lines; start the build log | Devin turns the edge cases into fixture tests in ingest/ |
| 11:30 am | Merge 1 to main (rebase on origin/main first); update .memory/state.md | Judge clip if a judge is free and the organisers said yes (5 minutes) | n/a |
| 11:30 am–12:30 pm | /receipt and /ask with evidence ids; failure-report writer; audit log | Capture panel to /receipt; the QR upload page; test with the trip receipts | Devin: the n8n close and Slack approval in integrations/ |
| 12:30 pm | Merge 2: the close and /receipt must work end to end; update .memory/state.md | Codex’s read-only reviewer over main | Devin’s pr-reviewer playbook on open pull requests |
| 12:30–1:30 pm | ElevenLabs agent on /ask with {{token}} lines, and the receipt confirmation line; qa-eval.py on the 20 questions | 12:35–1:00 feedback calls and the Alfrd mentor (judge clip here if not done); 1:00–1:25 the walk-in | Antigravity: proof panel and Model mix ring |
| 1:30 pm | Merge 3 and feature freeze (the kit’s rule: 90 minutes before the 3 pm deadline); full suite; /demo-check; the self-fixing loop on every red | Pick the build-log stories and the quotes; last chance for the judge clip | n/a |
| 1:45 pm | Fixes from /demo-check only | Film from above on the table-edge rig, then screen-record; record the spoken-question moment | n/a |
| 2:15 pm | Edit with Pansh | Cut: captions, judge tags, the quote card, the judge clip | n/a |
| 2:30 pm | Submit on BuilderBase together and open the link on another phone | Same | n/a |
| 2:30–3:00 pm | Buffer, for fixes to the video only | Same | n/a |
| 3:00–4:42 pm | Real numbers into the engine; the C key and six code cards from the final commit | Rehearse the judge's receipt drop, the QR upload and the six code answers | n/a |

Phone alarms at 12:30, 1:00, 1:30 (the freeze) and 2:30 pm. Videos are due at 3 pm; submitting at 2:30 leaves the half hour the master plan asks for.
In the master plan's "Adapting at 10:00" table, the hardware column becomes: the Shoebox on every row where the data has documents, the counter puck where it has none.
### Tonight and tomorrow morning: the checklist
**Tonight**
- **Pansh: send the feedback message** (in Real users on the day) to two or three people, and note who says yes.
- **Pansh: online check-in** from Rest Up's email, if it isn't done yet.
- **Both: build the Shoebox** from the build sheet: a free box from the hostel desk or recycling, a dark pen, paper, and tape or rubber bands.
- **Pansh: camera test in the box.** On the presenting Mac, open Photo Booth or QuickTime's New Movie Recording and check the iPhone appears as a camera; then open any Chrome page that asks for the camera and check the iPhone is in its list. Photograph a real receipt inside the box. If it's dark or glary after the free fixes, plan the 9 am light stop; if not, buy nothing. If the presenting laptop isn't a Mac, the fallback is a photo AirDropped or uploaded from the phone.
- **Both: one envelope for every receipt from the trip** (train, hostel, food). They're tomorrow's stress test.
- **Rob: check the Models API says Haiku 5.5 takes images,** and note it in SPEC. Claim the Devin, ElevenLabs and n8n perks from the event email. Keys go in a local .env, never in git.
- **Rob: the C key** in the NVIDIA engine (repo search, snippet slide, two-sentence explanation), tested on the engine's own code.
- **Rob: reword the no-pre-built note** in the starter kit's AGENTS.md and SPEC, so the agents don't refuse to reuse code now that it's allowed.
- **Both: agree the split out loud:** Rob on backend/, Pansh on frontend/ and the story, Devin on ingest/ and integrations/, each in a worktree.
- **Pansh: decide on neon-hydrogen-team** for frontend/; if yes, run its hook test tonight.
- **Bad Wi-Fi plan:** a phone hotspot, the USB cable for the camera, dry-run mode for n8n and ElevenLabs, and offline copies of this doc and the build sheet on both phones.
- **Charge everything;** pack cables, a power bank, passports and railcards.
- **Both: read the router table and the safeguards once,** so either of you can explain them in Q&A.
**Tomorrow morning**
- Leave about 8:30 am with the box, the receipts envelope and the kit. Bakerloo line to Regent's Park, or one stop on to Baker Street for the light.
- Keep the breakfast receipt.
- **The 9:30 questions for the organisers:** Are judges on site during the build, and may we film one for 30 seconds about the problem, not our product? Is feedback from outside users during the build fine? Do the side prizes need their own submission? Will Alfrd's data include receipts or invoices as images or PDFs?
## Unverified: check on the day
- **The brief and the data.** Everything ranked above is a plan until 10:00.
- **LinkedIn.** My tools can't open LinkedIn pages, so the headlines for Sammi, Hari and Sunjana come from search results, not the profiles.
- **Hari:** McKinsey per the LinkedIn headline, Flax at Antler per Hari's own site. Both may be current; the lanyard settles it.
- **Sunjana at Wise:** only the event page's "judges from Wise" and earlier research; no page I opened names Wise.
- **Louis Le:** nothing public beyond the organiser's post and the event's host list.
- **Alexander:** the Meta privacy, HSBC and Duedil roles come from self-written mentoring profiles (medium).
- **Peter:** the Saffery article is undated; the master plan's brief says ACA trainee.
- **Continuity Camera in a browser:** Apple's page doesn't say it works in Chrome; test tonight.
- **Haiku 5.5 reading images:** check the Models API tonight; the router falls back to Sonnet 5.5 if not.
- **Voice speed on Sonnet 5.5 at low effort:** measure at 12:30; aim for about 4 seconds.
- **Cost per receipt:** about a penny or less is my estimate; the step log will show the real figure.
- **Prize criteria:** none are published; the criteria table is a prediction.
- **"LaneGraph":** I've assumed LangGraph.
- **Left out:** a £3,000 Making Tax Digital penalty figure I couldn't confirm on gov.uk.
- **Shop and café hours:** from Google's listings and Robert Dyas's own store page, not checked in person.
- **Robert Dyas stock and prices:** its site shows online prices, not in-store stock.
- **Travel times:** my estimates.
- **Judges on site during the build, and whether filming one is allowed:** not published; the 9:30 question settles both.
- **Alfrd mentor availability:** unknown until 9:30.
- **The QR upload page:** needs a public link and venue Wi-Fi that allows it; untested.
- **neon-hydrogen-team:** read, not run.
- **Rules on outside help:** none published; ask at 9:30.
- **Competitor features.** Taken from each company’s public help and product pages, and one vendor’s comparison of a rival. I couldn’t sign in to try any of them, and features change.
- **How big the niche is.** I found no UK figure for hours spent chasing receipts, so say “receipts are solved, chasing isn’t” and use the Bright figures, never a made-up number.
- **Whether Alfrd already gets receipts back from owners.** Its site says it asks; ask an Alfrd person at check-in what happens to the answer.
## Sources: pages opened for this update
- Event and Alfrd: [ALFRD Hackathon on Luma](https://luma.com/jl7wx52x), [Alfrd's Luma calendar](https://luma.com/calendar/cal-2TjPgNT6UJNriuA), [Alfrd](https://alfrdhq.com/)
- Peter: [Saffery interview](https://www.saffery.com/insights/articles/navigating-the-path-from-university-to-a-career-in-accounting/), [Luma profile](https://luma.com/user/usr-2B9fQtIyabUXDVu), [Companies House](https://find-and-update.company-information.service.gov.uk/company/12704374/officers), [Kickstart newsletter](https://kickstartglobal.substack.com/p/the-founders-getting-space-right), [Kickstart on Reletter](https://reletter.com/publications/kickstart-global)
- Hari: [Hari's site](https://hariprasad.xyz/), [Saturn's London hackathon](https://luma.com/x2zbseuk), [Saturn on tech.eu](https://tech.eu/2025/10/22/y-combinator-backed-saturn-raises-15m-to-make-financial-advice-affordable-for-all/)
- Sunjana: [Business Standard](https://www.business-standard.com/immigration/h-1b-visa-woes-why-this-indian-techie-left-the-american-dream-for-uk-126020301230_1.html), [Business Today](https://www.businesstoday.in/nri/visa/story/did-everything-right-and-still-had-to-leave-ai-engineer-exits-us-after-h-1b-visa-setbacks-514201-2026-02-02), [Wise fincrime ML](https://wise.jobs/blog/2026-9/keeping-millions-safe-scaling-fincrime-machine-learning-at)
- Alexander: [Codementor](https://www.codementor.io/@sando), [Mentoring Club](https://www.mentoring-club.com/profiles/alexander-rashkov), [Pony Studio interview](https://pony.studio/design-for-growth/scaling-high-performing-engineering-teams-alex-rashkov-engineering-manager-meta)
- Louis and Cognition: [Building in London](https://cognition.com/blog/building-in-london), [DeepWiki MCP](https://docs.devin.ai/work-with-devin/deepwiki-mcp)
- Stephen: [Cointelegraph](https://cointelegraph.com/news/solana-community-lead-uk-by-election-pension-self-custody)
- UK evidence: [HMRC on Making Tax Digital](https://www.gov.uk/government/news/act-now-864000-sole-traders-and-landlords-face-new-tax-rules-in-two-months), [HMRC VAT records](https://www.gov.uk/charge-reclaim-record-vat/keeping-vat-records), [Bright survey](https://www.internationalaccountingbulletin.com/news/mtd-increases-workload-for-60-of-accountancy-practices-bright-finds/)
- Build: [Apple Continuity Camera](https://support.apple.com/102546), [LangGraph graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts); model ids and prices from Anthropic's Claude API model reference
- Shopping: Robert Dyas's Baker Street store page and its battery lights listing; Argos's product and store stock pages for the phone tripod and the push lights.
- Walk-ins: Google's listings for the four places.
- Code: Rob's alfrd-hackathon, nvda-live-pitch, live-presenter and neon-hydrogen-team repos on GitHub, read only.
- CAD: drawn in OpenSCAD; the files are in the Shoebox CAD folder above.
- Competitors: [Dext on requesting paperwork](https://help.dext.com/en/articles/416736-requesting-paperwork-for-bank-transactions), [Dext vs AutoEntry](https://dext.com/uk/resources/compare/dext-vs-autoentry), [Xero smart document capture](https://blog.xero.com/product-updates/smart-document-capture/), [Pleo missing receipt reminders](https://pleohelp.freshdesk.com/support/solutions/articles/103000402666-missing-receipt-reminders), [Capital on Tap receipt chasers](https://help.capitalontap.com/en-gb/help/receipt-chasers), [Tide receipt importer](https://www.tide.co/support/features/receipt-importer/), [Sage hidden hours research](https://www.sage.com/en-gb/blog/the-hidden-hours-of-accountancy-sage-research/)
- Rob’s repos, read only on Dec 4 around 11 pm: alfrd-hackathon at faafd37, nvda-live-pitch at 1441702, live-presenter at 309aa5a plus branch claude/project-thread-ultctd at f3e6d53, neon-hydrogen-team at 74ff808.
- Demo video tools, read Dec 5: Remotion’s Agent Skills, licence and templates pages; Cap’s home page; Sparkflow’s hackathon video pull request; WinReach’s video README; the AI Tinkerers and ElevenLabs hackathon video guides; Railway’s and InsForge’s hackathon winner posts.
- Voice assistant and Alfrd, read Dec 5: ElevenLabs’ webhook tools docs; n8n’s Slack approvals docs; Alfrd’s site summary; the official brief doc.
