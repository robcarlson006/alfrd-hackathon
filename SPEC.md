# SPEC.md — ALFRD Hackathon Project Specification

> **Status**: TEMPLATE — Fill this out during `/kickoff` at the start of the hackathon. Do not commit pre-built product code before the event.

## 1. Track & Problem Statement
- **Selected Track**: `[ALFRD Track: Agents in the Middle | Payments/Solana Track: Money That Moves]`
- **Side Challenges**: `[ElevenLabs | n8n | None]`
- **Target Persona**: `[e.g., Controller / FinOps Lead / Treasury Analyst]`
- **Pain Point**: `[1-2 sentences on the exact manual reconciliation, close, or settlement bottleneck]`

## 2. Core Workflow (End-to-End Demo Loop)
1. **Ingest**: `[Input format: CSV, PDF invoice, bank feed, webhook, or on-chain event]`
2. **Deterministic Match / Compute**: `[Exact Python Decimal / integer cents rules + tolerance thresholds]`
3. **Agentic Exception Resolution**: `[Where the AI agent resolves ambiguity, drafts explanations, or routes approvals]`
4. **Audit & Settle**: `[Immutable audit log + export / payout / close sign-off]`

## 3. Architecture & Stack
- **Backend**: `[e.g., Python FastAPI + SQLite/Postgres + Decimal ledger]`
- **Frontend**: `[e.g., Next.js / Vite + React + templates/fintech-tokens.css]`
- **Integrations**: `[Devin / ElevenLabs / n8n / Solana]`

## 4. Data Contracts
- Define exact JSON schemas for primary entities (`Transaction`, `Invoice`, `ReconciliationMatch`, `AuditEvent`) before splitting work across teammates or agents.

## 5. Duo Ownership Split
- **Partner A**: `[Backend / Matching Engine / Integrations]`
- **Partner B**: `[Frontend FinOps Console / Demo Flow / Pitch & Video]`

## 6. 2-Minute Demo Script (BuilderBase + Live Pitch)
- `0:00–0:20` — Problem & real-world FinOps cost.
- `0:20–1:15` — Live product walkthrough (upload -> deterministic match -> exception triage -> audit trail).
- `1:15–1:45` — Architecture & why it is production-viable (deterministic math, auditability, speed).
- `1:45–2:00` — Impact & next steps.
