# ASSURE Voice — QA check (frontend + repo audit)

**Checked against:** `origin/haslemog99/assure-proposal:docs/ASSURE-VOICE.md` §10
**Scope:** `frontend/src/VoicePanel.tsx` ("Talk to CloseOS" drawer), its wiring in `App.tsx` / `api.ts`, and a repo-wide audit. `backend/voice/` and `ios/` were not touched.

## Status of the voice backend

No `backend/voice/` package exists on `main` or on any remote branch on 2026-12-05. `/api/voice/sessions`, `/api/voice/query`, `/api/voice/ask` and `/api/voice/sessions/{id}/end` return 404 against the current API. The panel follows the §6 response shape (`answer_text`, `scope`, `facts`, `finding_refs`, `evidence_refs`, `uncertainties`, `suggested_follow_up`, `speech.audio_base64`). It reads fields defensively, the same way `api.ts` already reads the practice queue and price audit. Request shapes the panel sends:

| Endpoint | Request | Notes |
|---|---|---|
| `POST /api/voice/sessions` | JSON `{channel: "browser"}` | Reads `session_id`, optional `session_token` / `token`, `greeting`, `expires_at` |
| `POST /api/voice/query` | JSON `{session_id, transcript}` | `Authorization: Bearer <token>` when a token was issued |
| `POST /api/voice/ask` | multipart `session_id` + `audio` (webm/ogg/mp4 from `MediaRecorder`) | Server transcribes; `transcript` in the response replaces the placeholder |
| `POST /api/voice/sessions/{id}/end` | empty, `keepalive` | Also called when the drawer closes or unmounts |

The panel was exercised end-to-end in Chrome against the real CloseOS API plus test-only stub voice routes (kept outside the repo). Checked: session start, ambiguous question shows the clarification state, Larkhall question shows facts and refs, follow-up chip, 503 shows the safe message, end session keeps the transcript visible. Microphone capture was not exercised (headless VM, no audio device).

## §10 acceptance criteria

Legend: **FE pass** = frontend behaviour verified; **Backend** = depends on the unbuilt voice service; **Fail** = not met.

| # | Criterion | Status | Evidence / gap |
|---|---|---|---|
| 1 | Start a voice session via the chosen path | FE pass | Browser fallback. "Talk to CloseOS" opens the drawer and calls `POST /voice/sessions`. Disabled in offline demo mode, so no answers are made up. |
| 2 | Transcript visible / reviewable | FE pass · Backend | Typed questions are shown as typed. Spoken questions show the server `transcript` from `/voice/ask`. The transcript stays on screen after the session ends (in memory only). |
| 3 | Larkhall question routed to real ASSURE services | Backend | Needs `backend/voice`. The panel only forwards the text. |
| 4 | Answer reflects current data with finding/evidence refs | FE pass · Backend | `facts`, `finding_refs` and `evidence_refs` are shown verbatim. Object refs are shown as `id (source_file · row)`. |
| 5 | Follow-up keeps client/period context | FE pass · Backend | Every turn sends the same `session_id` and bearer token. The `scope` badges show what the server holds. The client keeps no context of its own. |
| 6 | Ambiguity triggers clarification | FE pass · Backend | `needs_clarification` / `clarification_required` / `intent: "clarification"` shows a "Clarification needed" badge. |
| 7 | READY only when the filing gate says READY | FE pass · Backend | The panel never works out or rewrites a status. It shows `facts[].value` exactly as returned. |
| 8 | Voice cannot change calculations, policy outcomes or filing status | FE pass · Backend | The panel calls only the four voice endpoints. It has no access to `decide`, `ingest`, sign-off or export. There are no write controls. |
| 9 | Unauthenticated/unauthorised caller gets no client data | FE pass · Backend | 401/403 shows "not authorised — no client information was disclosed" and drops the session token. Server-side enforcement and telephony PIN auth are unbuilt. |
| 10 | Provider failure gives a safe response | FE pass | Offline, 5xx, 404/410 (expired) and 422 each show a fixed message that contains no data. Failed audio playback falls back to an on-device (`localService`) `speechSynthesis` voice only, so answer text never reaches a cloud speech provider; with no local voice the answer stays as text. A denied microphone or missing `MediaRecorder` falls back to typing. |
| 11 | No credentials or sensitive transcripts committed or logged | Pass | History scan below is clean. The frontend has no `console.*` calls. The token and transcript live only in component state and are dropped when the drawer closes. |
| 12 | README states telephony vs browser fallback | **Fail** | `README.md` does not mention ASSURE Voice or its delivery path. `.env.example` has no `TWILIO_*` / `VOICE_*` keys, so the telephony gate (§2.2) fails and the demo path is the browser fallback. Suggested README line (outside this PR's ownership): *"ASSURE Voice runs as an in-app browser panel (microphone + typed fallback, ElevenLabs or browser speech). No real phone number or telephony provider is used in this demo."* |

## Repo audit

| Check | Result | How |
|---|---|---|
| Secrets in git history | Clean | `git log --all -p` grep for `sk-ant-`, `sk-proj-`, `ghp_`, `github_pat_`, private-key headers, and `ELEVENLABS_API_KEY=` / `TWILIO_AUTH_TOKEN=` / `N8N_*KEY=` with values. Only `.env.example` (empty values) is tracked. |
| Secrets in logs | Clean | No backend `print` / `logging` of keys, tokens or transcripts. |
| Float money math (backend) | Clean | `backend/engine/money.py` raises on `float`. The working-papers exporter rejects floats. The remaining `float` hits are HTTP timeouts and column widths. |
| Float money math (frontend) | Clean | `secondary.tsx` uses `BigInt` minor units. `Number()` is used only to place chart points. The voice panel does no arithmetic. |
| Portable paths | Pass | `scripts/verify-setup.py` reports VERIFICATION PASSED (31 files, portable, clean git + origin). |
| Frontend build | Pass | `cd frontend && npm run build` (tsc + vite). |

## Gotchas found

- `backend/ingest/requirements.txt` allows `pypdf>=4.0,<8`. With pypdf 7.2.0 `parse_sales_invoice` crashes (`number` is `None`), so `/api/health` returns 500. pypdf 5.4.0 works. Pin `<6` (backend owner).
- Run `scripts/verify-setup.py` with `.venv/bin/python` on hosts whose system Python is older than 3.11 (needs `tomllib`).
