# ASSURE Voice — Conversational Financial Intelligence

**Status:** Proposed team feature / implementation-ready design  
**Target:** ALFRD Hackathon — Agents in the Middle  
**Primary user:** Fiona Keane (practice partner), with access scoped to the authenticated caller  
**Product boundary:** Voice is an interface to the existing CloseOS/ASSURE services, not a separate accounting brain.

## 1. Product intent

ASSURE Voice lets an authorised accountant call the practice's ASSURE assistant and ask, in ordinary language, what is happening across clients or within a specific client and accounting period.

Example questions:

- "What's happening with Larkhall?"
- "Why isn't the period ready for filing?"
- "What changed since the last review?"
- "Which clients need my attention today?"
- "Explain the largest unresolved discrepancy."
- "What evidence are we waiting for?"
- "Where did this VAT figure come from?"

The answer must come from the same current financial records, reconciliation outputs, assurance findings, evidence relationships, filing status and audit history used by the dashboard.

**Product promise:** ask a question by voice; receive a concise answer that can be traced back to the underlying accounting evidence.

## 2. Delivery decision: telephone first, browser fallback

The requested experience is a real telephone call where a user dials a number and speaks to ASSURE. Implement this if the team has access to the required provider account, phone number and public HTTPS webhook deployment.

### 2.1 Telephone MVP (preferred)

First inspect the repository and deployment environment for an existing telephony integration and configured credentials. Do not assume credentials exist and never commit them.

Preferred integration path:

- **Telephony adapter:** Twilio Programmable Voice (or an equivalent provider already configured by the team).
- **Inbound call:** user dials the configured ASSURE number.
- **Call webhook:** provider sends the inbound call event to a public HTTPS FastAPI endpoint.
- **Caller verification:** validate the provider webhook signature; then authenticate the caller against an explicit allowlist and require a separate PIN or other second factor before disclosing client financial information. Caller ID alone is not sufficient authentication.
- **Speech input:** use provider speech gathering or a secure media-stream/STT adapter. Keep provider-specific code behind an interface.
- **Query:** send the transcript to the ASSURE voice query service.
- **Speech output:** return a short spoken response using provider TTS or the configured ElevenLabs voice integration.
- **Follow-up:** keep a bounded call session so the caller can ask follow-up questions without repeating client and period context.
- **Hang-up:** close the session and apply the configured transcript/recording retention policy.

Do not expose an unauthenticated endpoint that allows anyone who knows the number to query client records. Do not rely on caller ID as the only access control.

### 2.2 Telephone feasibility gate

Before implementation, verify all of the following:

1. A telephony provider account is available.
2. An inbound phone number is available or can be provisioned in time.
3. The provider credentials are available through environment variables/secrets.
4. A public HTTPS webhook URL can reach the FastAPI service.
5. Provider webhook signature validation can be implemented and tested.
6. The provider's speech input/output path works in the target deployment region.

If any critical dependency is unavailable within the team's agreed timebox, do not block the product build. Implement the browser voice fallback below and leave the telephony adapter contract in place.

Suggested environment variables (names are illustrative; align with existing project conventions):

- `TWILIO_ACCOUNT_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_PHONE_NUMBER`
- `PUBLIC_BASE_URL`
- `VOICE_ALLOWED_CALLERS`
- `VOICE_PIN_HASH`
- `ELEVENLABS_API_KEY` (only if ElevenLabs is selected)

No secret values belong in Git, logs, screenshots or demo documentation.

### 2.3 Browser fallback

If real telephony is not feasible, deliver a call-like voice panel inside the dashboard:

1. User selects **Talk to ASSURE**.
2. Browser requests microphone permission and clearly indicates when the microphone is active.
3. Speech is transcribed and shown to the user.
4. The same query router and read-only ASSURE services are called.
5. The answer appears as text and is spoken back using browser speech synthesis or the configured voice provider.
6. Follow-up questions retain the current client/period context.
7. User can end the session and inspect the transcript.

Use browser-native speech APIs only as a fallback where supported; keep STT and TTS behind replaceable adapters. Do not make the accounting/query engine dependent on a particular browser or voice vendor.

## 3. User experience

### Opening a session

For telephone:
- A concise greeting identifies the service.
- Authenticate the caller before exposing client information.
- If authentication fails, disclose no client-specific information and terminate or route to a safe help message.

For browser:
- Show a clear session state: idle, listening, processing, speaking, error.
- Make microphone permission and recording state explicit.
- Provide a visible mute/end-session control.

### Example interaction (illustrative only)

**Caller:** "What's happening with Larkhall?"

**ASSURE:** "I can see the current Larkhall close. The period is not ready for filing because there are open assurance findings. Would you like the reconciliation issue first or the missing-evidence item?"

**Caller:** "Why is the reconciliation issue open?"

**ASSURE:** "The proposed payout does not reconcile to the source activity under the current review. I can identify the source records and the difference. I cannot mark the period ready while the finding remains unresolved."

These are example utterances, not claims about the actual dataset or current engine output. At runtime, the answer must use actual retrieved findings and figures.

## 4. Core query capabilities

### A. Practice briefing

Questions:
- "Give me my morning briefing."
- "Which clients are blocked from filing?"
- "What needs attention today?"

Retrieve the current queue and its deterministic ranking. Explain the ranking reason and use only verified deadlines and current finding states.

### B. Client status

Questions:
- "What's happening with Larkhall?"
- "Is Larkhall ready?"
- "What is outstanding for Q3?"

Retrieve the selected client's current period, close summary, open findings, evidence gaps and filing-gate state.

### C. Finding investigation

Questions:
- "Why is this payout flagged?"
- "What supports this figure?"
- "What would resolve this ASK finding?"

Retrieve the exact finding, policy code/version, facts, evidence references and suggested action. Explain the difference between `SUPPORTED`, `CONTRADICTED` and `ASK`.

### D. Change and impact briefing

Questions:
- "Has anything changed since the last review?"
- "What happened after the new receipt arrived?"
- "Which figures changed after This Week was ingested?"

Use the actual before/after impact result and append-only decision history. Do not infer a financial change from timestamps alone.

### E. Evidence questions

Questions:
- "Where did this VAT figure come from?"
- "Which source file supports this transaction?"
- "Are there conflicting documents?"

Return source filename and row/page/message reference where available, linked records and applicable policy. In the browser dashboard, evidence references should open the relevant trace view.

## 5. Architecture

Voice must call the same service layer used by the dashboard. Do not duplicate reconciliation, VAT calculations, policy evaluation, filing-gate logic or queue ranking inside a voice agent.

```text
Telephone provider (preferred)                 Browser voice panel (fallback)
  inbound number                                  microphone + session controls
  webhook signature validation                   STT / transcript display
  caller authentication                           TTS / spoken response
  speech input/output adapters                              |
              |                                              |
              +----------------------+-----------------------+
                                     |
                              Voice session API
                                     |
                              Query router
                 client / period / intent / permissions
                                     |
                           Read-only ASSURE services
             +-----------------------+-----------------------+
             |                       |                       |
        Close summary          Findings & policies       Evidence graph
             |                       |                       |
        Filing gate             Decision history          Impact analysis
             +-----------------------+-----------------------+
                                     |
                           Grounded answer composer
                                     |
                         text response + speech adapter
```

Recommended separation:

- `TelephonyProvider`: inbound call lifecycle, webhook validation, speech transport.
- `SpeechToTextProvider`: transcript generation.
- `TextToSpeechProvider`: audio response generation.
- `VoiceSessionService`: session state and bounded conversation context.
- `VoiceQueryRouter`: intent, client, period and query-plan selection.
- `AssureQueryService`: read-only access to the existing domain services.
- `GroundedAnswerService`: compose a concise answer from retrieved facts and references.

Use FastAPI for the HTTP layer. Provider adapters should be replaceable and independently testable.

## 6. Grounded answer contract

A factual answer about a client's financial position must be backed by retrieved ASSURE data.

Illustrative response shape (align field names with existing Pydantic models before implementation):

```json
{
  "session_id": "voice-session-id",
  "transcript": "Why isn't Larkhall ready?",
  "answer_text": "The period is not ready because open assurance findings remain.",
  "scope": {
    "client_id": "larkhall",
    "period": "Q3"
  },
  "facts": [
    {
      "label": "Filing status",
      "value": "NOT_READY",
      "source": "filing_gate"
    }
  ],
  "finding_refs": ["finding-id"],
  "evidence_refs": ["record-id"],
  "uncertainties": [],
  "suggested_follow_up": "Would you like me to explain the first finding?",
  "speech": {
    "provider": "configured-provider",
    "audio_url": null
  }
}
```

Grounding rules:

- Never invent amounts, dates, clients, deadlines, policy text or evidence.
- If a query service returns no relevant data, say that the information is unavailable.
- If client or period is ambiguous, ask one short clarification before retrieving sensitive details.
- Preserve follow-up context within the authenticated session; confirm scope when switching client or period.
- Clearly distinguish proposed, estimated, unresolved and verified values.
- Say a period is READY only when the deterministic filing gate returns READY.
- The language model may summarise retrieved facts; it may not calculate accounting values or change finding outcomes.
- Include references in the UI/transcript even if they are not read aloud.

## 7. Security, privacy and operational controls

- Validate telephony provider webhook signatures on every webhook request.
- Authenticate callers before revealing client data. Caller ID is not sufficient.
- Enforce user role and client-level permissions on every query, not just at session start.
- Use short-lived session tokens and expire sessions after hang-up or inactivity.
- Do not expose raw bank account details, credentials or unnecessary personal data in spoken responses.
- Do not execute payments, approve invoices, change supplier bank details, approve accounting treatments or submit filings through voice in the MVP.
- Keep voice actions read-only. Any future write action must use the existing authenticated dashboard approval flow and its audit controls.
- Treat transcripts, speech input and retrieved documents as untrusted data. Prompt injection in a transcript or source document must never alter policy, permissions or tool access.
- Do not record calls by default unless explicitly required and appropriately disclosed. Define transcript retention, access and deletion policy before enabling persistent storage.
- Avoid logging full transcripts or sensitive financial data in application logs.
- Provide a safe error response if the provider, model or query service is unavailable.

## 8. API surface (proposed)

Align these routes with the existing API conventions before implementation.

### Shared query/session routes

- `POST /api/voice/sessions` — create an authenticated voice session.
- `POST /api/voice/query` — submit transcript text and return grounded answer plus references.
- `POST /api/voice/sessions/{session_id}/end` — end session and apply retention policy.
- `GET /api/voice/sessions/{session_id}/transcript` — retrieve transcript only for the authorised session owner, if retention is enabled.

### Telephone routes (only if telephony is configured)

- `POST /api/voice/telephony/inbound` — provider inbound-call webhook; validate signature before processing.
- `POST /api/voice/telephony/status` — call lifecycle/status webhook.
- Optional media-stream route only if the chosen provider/transport requires it.

Do not expose the shared query endpoint as an unauthenticated public endpoint.

Existing `POST /api/voice/briefing` should remain compatible. The proactive briefing and interactive voice query are related but distinct capabilities.

## 9. Hackathon implementation order

1. **Feasibility check:** inspect current repo integrations, environment configuration, deployment and available provider credentials. Report telephone feasibility with evidence; do not print secrets.
2. **Shared query service:** implement a read-only service over existing CloseOS/ASSURE domain functions.
3. **Grounded text query:** test questions and references without speech first.
4. **Telephone adapter:** if all feasibility gates pass, implement inbound call, signature validation, caller authentication, speech input/output and follow-up session.
5. **Browser fallback:** if any critical telephone dependency is unavailable within the timebox, implement the browser voice panel against the same query service.
6. **Security and tests:** test unauthenticated callers, unauthorised client access, ambiguous scope, prompt injection, provider failure and session expiry.
7. **Demo:** demonstrate a real question, a grounded answer, a finding explanation and a refusal to claim READY while the filing gate is blocked.

## 10. Acceptance criteria

The feature is complete only when:

1. A user can start a voice session using the selected delivery path.
2. Speech is converted into a transcript and the transcript is visible or otherwise reviewable.
3. A question about Larkhall is routed to actual ASSURE services.
4. The answer reflects actual current data and includes finding/evidence references.
5. A follow-up question retains the authenticated client/period context.
6. An ambiguous client or period triggers clarification rather than guessing.
7. A period is never described as READY unless the filing gate says READY.
8. The voice layer cannot change accounting calculations, policy outcomes or filing status.
9. An unauthenticated or unauthorised caller cannot retrieve client information.
10. Provider failure produces a safe fallback/error response.
11. No credentials or sensitive transcripts are committed or leaked to logs.
12. The README accurately states whether the demo uses real telephone infrastructure or browser fallback.

## 11. Team handoff

Suggested ownership split, subject to the coordinator updating the shared ownership ledger before implementation:

| Workstream | Suggested owner | Scope |
|---|---|---|
| Voice API and session service | Backend/API owner | Query/session contracts, permissions, grounded responses |
| Telephony adapter | Integrations owner (Devin workstream) | Provider feasibility, inbound webhook, signature validation, call lifecycle |
| Speech adapters | Integrations owner | STT/TTS adapters and ElevenLabs configuration |
| Browser fallback UI | Frontend owner | Talk panel, listening/speaking states, transcript and references |
| Security and evaluation | QA/coordinator | Caller auth, client scope, prompt-injection and failure tests |

Avoid overlapping ownership of the same files. Record the chosen provider, credentials availability (never the values), endpoint contracts and fallback decision in the team's progress ledger.

## 12. Demo script

1. Start an authenticated call (or browser voice session if telephony is unavailable).
2. Ask: "Give me the Larkhall briefing."
3. ASSURE reports the actual filing state and highest-priority open findings.
4. Ask: "Why is the first issue open?"
5. ASSURE explains the deterministic policy result and cites the source records.
6. Ask: "What changed after the latest evidence arrived?"
7. ASSURE summarises the actual impact-analysis result.
8. Ask it to mark the period ready; ASSURE explains that voice cannot bypass the filing gate and that the period remains in its actual state.

The demo must use real repository data and live engine results. Do not use the illustrative answers in this document as fabricated demo output.
