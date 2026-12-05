# ASSURE — Evidence-First Filing Assurance Proposal

> **Status:** proposal on a personal branch; does not amend the locked CloseOS contract in `SPEC.md`.
>
> **Demo scope:** one complete vertical slice for **Larkhall Coffee Roasters** (`larkhall`), using only evidence files and metadata present in this repository. This document deliberately makes no claim that a particular client workflow, deadline, or source fact exists until it is loaded and linked by the application.

## 1. Product thesis

ASSURE is a small, deterministic assurance layer for finance operations. It does not decide that a filing is safe because a model says so. It represents the evidence and its dependencies explicitly, applies review rules independently, records every decision immutably, and blocks a filing whenever required evidence is absent, inconsistent, or changed.

The hackathon story is simple:

1. ingest the Larkhall demo evidence;
2. trace an assertion through a graph of evidence and calculations;
3. run an independent deterministic reviewer;
4. show the reviewer finding and the filing gate separately;
5. change or remove one evidence item, then show every affected assertion, decision, and filing state; and
6. prove the same inputs and rule version reproduce the same outcome.

The result is an assurance workflow that is inspectable by a human reviewer, not an opaque automated approval.

## 2. Hackathon boundaries

### In scope

- Python **FastAPI** API and a small Python workflow.
- An in-memory **NetworkX** evidence/dependency graph reconstructed from JSONL on each run.
- Larkhall as the only end-to-end demo client slice.
- Deterministic independent assurance review, evidence provenance, filing gates, impact analysis, and a portfolio-style risk/deadline queue.
- Append-only, versioned JSONL records and reproducible adversarial mutation checks.

### Explicitly out of scope

- MongoDB, LangGraph, background orchestration, vector search, and multi-service infrastructure.
- LLM-generated accounting arithmetic, autonomous filing, or automatic resolution of uncertain evidence.
- Claiming that data, deadlines, or client procedures exist when they have not been verified from the repository inputs.

**Optional supporting feature:** PQC / ML-DSA may sign a run manifest or decision-log digest if a compatible library and time permit. It is a verification enhancement, not the core demo. The core proof is deterministic evidence, rule versions, content hashes, and reproducible results.

## 3. Core model

Each client is a logical partition. The initial demonstration contains Larkhall only; the model is intentionally able to place additional verified client records into the same queue later without inventing them.

### 3.1 Records

| Record | Purpose | Required provenance |
|---|---|---|
| `EvidenceItem` | A source file, row, snippet, or extracted value used by a review. | `evidence_id`, `source_path`, `source_locator`, `content_hash`, `ingested_at`, `parser_version` |
| `Assertion` | A testable statement used by a calculation or filing. | `assertion_id`, `client_id`, `statement`, `period`, `rule_version` |
| `Dependency` | Directed relationship between evidence, assertions, calculations, and decisions. | `from_id`, `to_id`, `relation`, `created_by` |
| `ReviewFinding` | Independent conclusion about one assertion. | `finding_id`, `assertion_id`, `outcome`, `reason_codes`, `reviewer_version` |
| `FilingAssessment` | Readiness decision for a filing candidate. | `filing_id`, `filing_state`, `required_assertions`, `gate_version` |
| `DecisionEvent` | Immutable account of an action, review, override, or state change. | `event_id`, `sequence`, `timestamp`, `actor`, `version`, `payload_hash` |

Money remains exact decimal strings and calculations remain deterministic, consistent with the repository-wide financial-math rules.

### 3.2 Graph

The NetworkX directed graph uses stable IDs as node keys and typed edges:

```text
EvidenceItem --SUPPORTS/CONTRADICTS--> Assertion --DERIVES--> Calculation
EvidenceItem --REQUIRES_CLARIFICATION--> Assertion
Assertion --REQUIRED_FOR--> FilingAssessment
Assertion --REVIEWED_BY--> ReviewFinding
DecisionEvent --CHANGED--> any affected node
```

The graph never replaces source data. It is a queryable index of source provenance and dependency relationships. Every edge points back to a JSONL record and its version.

## 4. Independent assurance review

The independent reviewer is a pure Python rule evaluator. It consumes the evidence graph and declared review rules; it does not reuse an upstream workflow's status as evidence of correctness.

For each assertion it emits exactly one finding outcome:

- **`SUPPORTED`** — all required evidence exists, is current for the reviewed version, and passes the applicable deterministic checks.
- **`CONTRADICTED`** — verified evidence conflicts with the assertion or a deterministic check fails.
- **`ASK`** — evidence is missing, ambiguous, stale, or cannot be assessed by the implemented rules.

A finding is not a filing decision. This split is intentional: an assertion can be supported while the filing is still not ready because another required assertion is unresolved.

### Review rule contract

Each rule is versioned and declares:

```json
{
  "rule_id": "evidence.required.v1",
  "requires": ["evidence_kind", "content_hash", "source_locator"],
  "on_missing": "ASK",
  "on_conflict": "CONTRADICTED",
  "on_pass": "SUPPORTED"
}
```

The application records the rule ID, rule version, input evidence IDs, reason codes, and result in the decision log. Human overrides are separate events and cannot silently overwrite the reviewer result.

## 5. Filing gate and states

Filing readiness is a separate deterministic gate. Its only states are:

| State | Meaning |
|---|---|
| **`READY`** | Every required assertion has a current `SUPPORTED` finding and no blocking integrity or provenance check fails. |
| **`NOT_READY`** | A required assertion is `CONTRADICTED`, a required source has changed without re-review, or a required gate check fails. |
| **`REVIEW_REQUIRED`** | One or more required assertions are `ASK`, an override needs a human decision, or the rule set intentionally cannot determine readiness. |

The gate returns the exact blocking assertion IDs, latest finding IDs, evidence IDs, and rule/gate versions. A caller therefore gets a reasoned hold rather than a generic red status.

## 6. Append-only evidence and decision log

Persistence stays deliberately lightweight:

```text
data/assure/
  evidence.jsonl
  assertions.jsonl
  dependencies.jsonl
  findings.jsonl
  filings.jsonl
  decision-log.jsonl
  mutation-runs.jsonl
```

Each line includes a schema version, stable ID, UTC timestamp, and a canonical payload hash. The decision log additionally carries a monotonic sequence number and a hash of the prior decision event. New versions are appended; records are never edited in place. A rebuild command reads the JSONL files, validates the chain, and reconstructs the NetworkX graph.

This provides hackathon-friendly auditability without introducing a database or workflow platform.

## 7. Workflow and FastAPI surface

The small API should make the demo executable, not become a broad product surface:

| Endpoint | Purpose |
|---|---|
| `POST /api/assure/ingest/larkhall` | Ingest repository-selected Larkhall evidence and write provenance records. |
| `GET /api/assure/graph/{assertion_id}` | Return upstream evidence and downstream dependants for a selected assertion. |
| `POST /api/assure/review/{assertion_id}` | Run the independent deterministic reviewer and append its finding. |
| `POST /api/assure/filings/{filing_id}/gate` | Evaluate the filing gate and append its readiness assessment. |
| `GET /api/assure/filings/{filing_id}` | Show current state, blockers, findings, evidence provenance, and decision history. |
| `POST /api/assure/impact` | Given an evidence ID/version, traverse downstream nodes and report affected assertions, findings, and filings. |
| `GET /api/assure/queue` | Return verified client records ordered by deadline and risk; with the demo data this may contain only Larkhall. |
| `POST /api/assure/evaluate/mutations` | Execute the seeded adversarial mutation suite and return the reproducibility report. |

All write endpoints append records rather than mutate historical decisions. Validation failures return an explicit reason and write an audit/decision event where appropriate.

## 8. Impact analysis and portfolio queue

### Impact analysis

When an evidence item changes, the application compares its content hash/version, marks its previous review dependencies stale, and traverses the directed graph. The response names:

- assertions that relied on the changed evidence;
- reviewer findings that must be rerun;
- filing assessments that are no longer current; and
- the next gate/review action.

No status is silently carried forward from an earlier evidence version.

### Cross-client risk/deadline queue

The queue is a read model over verified client partitions:

```text
priority = blocking_risk desc, deadline asc, stale_dependency_count desc
```

Records must carry their source for any deadline and risk signal. The Larkhall demo proves the queue mechanics with its own loaded data. Additional rows appear only after their evidence is ingested; the UI must show “not provided” rather than fabricate a deadline or risk for other clients.

## 9. Adversarial mutation evaluation and reproducibility

The evaluation suite tests assurance behaviour, not model eloquence. Start from a fixed baseline fixture and use a committed mutation manifest. Each mutation changes exactly one controlled condition, such as:

- remove required provenance;
- alter an evidence content hash;
- create conflicting evidence for an assertion;
- make a dependency stale after a decision;
- inject untrusted instructional text into a source payload; or
- attempt to bypass the filing gate with an upstream “approved” label.

For every case, the manifest declares the expected finding (`SUPPORTED`, `CONTRADICTED`, or `ASK`) and expected filing state. A run records fixture hash, mutation ID, seed, rule/gate/reviewer versions, output IDs, and canonical output digest.

Reproducibility acceptance criterion:

```text
same fixture hash + mutation manifest + seed + code/rule versions
=> same finding, filing state, and output digest
```

Any mismatch is a failed evaluation, visible in the demo rather than hidden by retries.

## 10. Demo sequence

1. Ingest the repository-selected Larkhall slice and show source paths, locators, and hashes.
2. Open one assertion and its NetworkX evidence/dependency view.
3. Run the independent reviewer and display `SUPPORTED`, `CONTRADICTED`, or `ASK` with reason codes.
4. Run the filing gate and show its independent `READY`, `NOT_READY`, or `REVIEW_REQUIRED` state.
5. Mutate or supersede one evidence record, then use impact analysis to show the filings and reviews that became stale.
6. Open the queue, which is structurally cross-client but contains only verified ingested records.
7. Execute one seeded mutation pack twice and compare the matching digest.

## 11. Build plan and acceptance checks

### Thin vertical slice

1. Define Pydantic models and JSONL append/validate helpers.
2. Load a small, verified Larkhall evidence fixture; emit provenance and a graph.
3. Implement one assertion, its independent reviewer, and a filing gate.
4. Add impact traversal, the one-client queue, and a narrow FastAPI surface.
5. Add seeded mutations and a single reproducibility command.

### Done when

- the demo runs from a clean checkout with documented Python commands;
- each displayed conclusion links to source path, locator, hash, and rule version;
- reviewer finding and filing state are displayed independently;
- the decision log is append-only and validates its chain;
- a changed evidence version invalidates downstream assessments visibly;
- the mutation suite asserts expected outcomes and repeatability; and
- no demo behaviour depends on MongoDB, LangGraph, an LLM calculation, or unverified client facts.

## 12. Relationship to the existing CloseOS work

This proposal complements the existing deterministic CloseOS direction: CloseOS can produce calculations and operational records; ASSURE independently tests whether the evidence and dependencies justify using a selected result in a filing decision. It does not replace the current `SPEC.md` or claim that integration has already been built.
