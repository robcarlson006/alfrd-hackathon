"""Keane & Keith CloseOS API (Larkhall Coffee Roasters Ltd).

Run from the repo root:
    uvicorn backend.api.main:app --port 8000

All money is serialised as decimal strings. No endpoint performs arithmetic
itself: everything is delegated to backend.engine (Decimal, ROUND_HALF_UP).
"""
from __future__ import annotations

import base64
import importlib
import mimetypes
import tempfile
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel, Field, StrictInt

from backend.engine import trust_shield as T
from backend.engine.advise_engine import profit_to_cash, simulate_steamline
from backend.engine.paths import PACK
from backend.engine.workspace import get_workspace
from backend.integrations.config import ConfigError
from backend.integrations.elevenlabs_client import ElevenLabsClient
from backend.integrations.n8n_client import N8nClient
from backend.ingest.price_audit import audit_price_lists
from backend.ingest.working_papers_export import export_working_papers
from backend.security.pqc_mldsa import PQCAuditLedger, tamper_test, verify_offline_bundle

app = FastAPI(title="Keane & Keith CloseOS", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Period = Literal["Q2", "Q3"]


class DecideBody(BaseModel):
    decision: Literal["approve", "flag", "chase"]
    note: str | None = None


class SimBody(BaseModel):
    monthly_kg: int = Field(1400, ge=0, le=20000)
    price_per_kg: StrictInt | str = "16.50"  # decimal string (or whole number); floats rejected
    payment_terms_days: int = Field(60, ge=0, le=120)
    upfront_deposit_pct: int = Field(0, ge=0, le=100)
    credit_facility_gbp: StrictInt | str = "0"


class SignOffBody(BaseModel):
    reviewer: str | None = None
    note: str | None = None


def _itw(include_this_week: bool | None) -> bool | None:
    return include_this_week


# ---------------------------------------------------------------- 1
@app.get("/api/health")
def health():
    ws = get_workspace()
    return {"status": "ok", "client": "larkhall", "this_week_ingested": ws.this_week_ingested}


# ---------------------------------------------------------------- 2
@app.get("/api/close/summary")
def close_summary(period: Period = "Q3", include_this_week: bool | None = Query(None)):
    return get_workspace().summary(period, _itw(include_this_week))


# ---------------------------------------------------------------- 3
@app.get("/api/close/vat-box/{box_num}")
def vat_box(box_num: int, period: Period = "Q3", include_this_week: bool | None = Query(None)):
    if not 1 <= box_num <= 9:
        raise HTTPException(404, "VAT box must be 1-9")
    return get_workspace().vat_box(box_num, period, _itw(include_this_week))


# ---------------------------------------------------------------- 4
@app.get("/api/exceptions")
def exceptions(include_this_week: bool | None = Query(None)):
    return get_workspace().exceptions(_itw(include_this_week))


# ---------------------------------------------------------------- 5
@app.post("/api/exceptions/{exc_id}/decide")
def decide(exc_id: str, body: DecideBody):
    ws = get_workspace()
    try:
        exc, ev = ws.decide(exc_id, body.decision, body.note)
    except KeyError:
        raise HTTPException(404, f"Unknown exception {exc_id}")
    out = {"exception": exc, "updated_summary": ws.summary(), "audit_event": ev.to_dict()}
    if body.decision == "chase":
        out["escalation"] = _escalate_chase(ws, exc, body.note, ev.event_id)
    return out


def _escalate_chase(ws, exc: dict, note: str | None, decision_event_id: str) -> dict:
    """Send the client chase to n8n (live if N8N_WEBHOOK_URL is set, dry_run otherwise). Always audited."""
    try:
        client = N8nClient()
        result = client.escalate(
            "closeos.client_chase",
            "critical" if exc.get("category") == "security" else "warning",
            exc["title"],
            idempotency_key=f"chase:{exc['id']}:{decision_event_id}",
            details={
                "exception_id": exc["id"],
                "code": exc["code"],
                "amount_gbp": exc["amount_gbp"],
                "vat_at_stake_gbp": exc.get("vat_at_stake_gbp", "0.00"),
                "suggested_action": exc["suggested_action"],
                "note": note or "",
                "chase_to": "Maya Fernandes (WhatsApp)",
            },
            source_refs=[{"source_file": e.get("source_file"), "source_row": e.get("source_row")} for e in exc.get("evidence", [])],
        )
        mode, status, key, http, err = result.mode, result.status, result.idempotency_key, result.http_status, result.error
    except (ConfigError, ValueError) as e:  # bad env config degrades to dry_run, never 500s the decision
        mode, status, key, http, err = "dry_run", "dry_run", f"chase:{exc['id']}:{decision_event_id}", None, f"{type(e).__name__}: {e}"
    action = "n8n_chase_dry_run" if mode == "dry_run" else ("n8n_chase_delivered" if status == "delivered" else "n8n_chase_failed")
    ev = ws.audit.emit("closeos-engine", action, exc["id"], f"n8n:{mode}", "0.00",
                       f"idempotency_key={key}" + (f" http={http}" if http else "") + (f" error={err}" if err else ""))
    return {"mode": mode, "status": status, "idempotency_key": key, "http_status": http, "error": err,
            "audit_event": ev.to_dict()}


# ---------------------------------------------------------------- 6
@app.post("/api/ingest/this-week")
def ingest_this_week():
    ws = get_workspace()
    result, ev = ws.ingest_this_week()
    return {"before_vs_after": result, "audit_event": ev.to_dict()}


# ---------------------------------------------------------------- 7
@app.get("/api/security/alerts")
def security_alerts():
    ws = get_workspace()
    out = []
    for a in T.all_alerts():
        d = a.to_dict()
        if a.category == "prompt_injection" and a.target_ref in ws.released:
            d["status"] = "released_by_reviewer"
        out.append(d)
    return out


# ---------------------------------------------------------------- 8
@app.get("/api/advise/profit-to-cash")
def advise_profit_to_cash():
    ws = get_workspace()
    return profit_to_cash(ws.this_week_ingested, ws.released_f)


# ---------------------------------------------------------------- 9
@app.post("/api/advise/steamline-sim")
def steamline_sim(body: SimBody | None = None):
    b = body or SimBody()
    try:
        return simulate_steamline(b.monthly_kg, str(b.price_per_kg), b.payment_terms_days, b.upfront_deposit_pct, str(b.credit_facility_gbp))
    except (ArithmeticError, ValueError) as exc:
        raise HTTPException(422, f"Invalid simulator input: {exc}")


# ---------------------------------------------------------------- 10
@app.get("/api/audit-log")
def audit_log():
    return [e.to_dict() for e in get_workspace().audit.events()]


# ---------------------------------------------------------------- 11
@app.post("/api/voice/briefing")
def voice_briefing():
    """Morning briefing: real ElevenLabs TTS when ELEVENLABS_API_KEY is set, deterministic dry_run otherwise."""
    ws = get_workspace()
    script = ws.briefing_script()
    try:
        result = ElevenLabsClient().text_to_speech(script)
        mode, status, audio, err, digest = result.mode, result.status, result.audio, result.error, result.script_sha256
    except ConfigError as e:
        mode, status, audio, err, digest = "dry_run", "dry_run", None, f"ConfigError: {e}", None
    live_ok = mode == "live" and status == "ok" and audio
    ws.audit.emit("closeos-engine", "voice_briefing", "elevenlabs" if live_ok else "dry_run",
                  f"tts:{mode}:{status}", "0.00", err or "briefing generated")
    return {
        "script": script,
        "audio_base64": base64.b64encode(audio).decode() if live_ok else None,
        "audio_url": None,
        "mode": "elevenlabs" if live_ok else "dry_run",
        "status": status,
        "script_sha256": digest,
        "error": err,
    }


# ---------------------------------------------------------------- practice queue (Fiona's Monday queue)
PRACTICE_CLIENTS = (
    ("larkhall", "Larkhall Coffee Roasters Ltd"),
    ("hughes", "Hughes Build & Renovate"),
    ("carter", "Helen Carter"),
    ("marram-moth", "Marram & Moth Ltd"),
    ("jordan-lee", "Jordan Lee"),
)
QUEUE_AS_OF = date(2026, 12, 7)  # Monday after the this-week pack (1-4 Dec 2026)
DONE_STATUSES = {"paid", "submitted"}


def _xlsx_rows(rel_path: str) -> list[dict]:
    import openpyxl

    wb = openpyxl.load_workbook(PACK / rel_path, read_only=True, data_only=True)
    ws = wb.worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    header = [str(h).strip() if h is not None else "" for h in rows[0]]
    return [dict(zip(header, r)) for r in rows[1:] if any(c is not None for c in r)]


def _dmy(value) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return datetime.strptime(str(value).strip(), "%d/%m/%Y").date()


def _fallback_practice_queue(as_of: date) -> dict:
    """Deterministic 5-client queue from firm/client-list.xlsx + firm/deadlines-tracker.xlsx (+ live Larkhall engine)."""
    clients = {r["Client"]: r for r in _xlsx_rows("firm/client-list.xlsx")}
    deadlines = _xlsx_rows("firm/deadlines-tracker.xlsx")
    out = []
    for slug, name in PRACTICE_CLIENTS:
        c = clients.get(name, {})
        open_items = sorted(
            (d for d in deadlines if d["Client"] == name and str(d["Status"]).strip().lower() not in DONE_STATUSES),
            key=lambda d: _dmy(d["Due Date"]),
        )
        nxt = open_items[0] if open_items else None
        days_left = (_dmy(nxt["Due Date"]) - as_of).days if nxt else None
        if days_left is None:
            rag = "green"
        elif days_left < 0 or days_left <= 7:
            rag = "red"
        elif days_left <= 30:
            rag = "amber"
        else:
            rag = "green"
        item = {
            "client_id": slug,
            "client_name": name,
            "client_type": c.get("Type"),
            "manager": c.get("Manager"),
            "vat_stagger": c.get("VAT Stagger"),
            "mtd_itsa_status": c.get("Income Tax MTD Status"),
            "monthly_fee_gbp": f"{Decimal(str(c['Monthly Fee (£)'])):.2f}" if c.get("Monthly Fee (£)") is not None else None,
            "open_obligations": len(open_items),
            "overdue_obligations": sum(1 for d in open_items if _dmy(d["Due Date"]) < as_of),
            "next_deadline": None if nxt is None else {
                "obligation": nxt["Obligation"],
                "period": nxt["Period"],
                "due_date": _dmy(nxt["Due Date"]).isoformat(),
                "days_left": days_left,
                "owner": nxt["Owner"],
                "status": nxt["Status"],
                "notes": nxt["Notes"],
            },
            "rag": rag,
            "live_engine": slug == "larkhall",
            "source_files": ["firm/client-list.xlsx", "firm/deadlines-tracker.xlsx", f"clients/{slug}/PROFILE.md"],
        }
        if slug == "larkhall":
            ws = get_workspace()
            k = ws.summary("Q3")["kpis"]
            alerts = T.all_alerts()
            item["engine"] = {
                "open_exceptions": k["open_exceptions"],
                "auto_matched_pct": k["auto_matched_pct"],
                "net_vat_due_gbp": k["net_vat_due_gbp"],
                "bank_closing_gbp": k["bank_closing_gbp"],
                "critical_security_alerts": sum(1 for a in alerts if a.severity == "CRITICAL"),
            }
            if item["engine"]["critical_security_alerts"]:
                item["rag"] = "red"
        out.append(item)
    rank = {"red": 0, "amber": 1, "green": 2}
    out.sort(key=lambda i: (rank[i["rag"]], i["next_deadline"]["days_left"] if i["next_deadline"] else 10**6, i["client_id"]))
    for n, i in enumerate(out, 1):
        i["priority"] = n
    return {"as_of": as_of.isoformat(), "clients": out}


@app.get("/api/practice/queue")
def practice_queue(as_of: date = Query(QUEUE_AS_OF)):
    """Fiona's Monday queue. Uses Devin's backend.ingest.practice_triage when merged, else a deterministic fallback."""
    reason = None
    try:
        mod = importlib.import_module("backend.ingest.practice_triage")
    except ModuleNotFoundError as e:
        if e.name not in ("backend.ingest.practice_triage",):
            raise
        mod, reason = None, "backend.ingest.practice_triage not installed"
    if mod is not None and hasattr(mod, "get_practice_queue"):
        try:
            data = mod.get_practice_queue()
            payload = data if isinstance(data, dict) else {"clients": list(data)}
            for row in payload.get("queue", payload.get("clients", [])):
                if isinstance(row, dict) and not row.get("obligation") and row.get("filing_type"):
                    row["obligation"] = row["filing_type"]
            return {"source": "practice_triage", "as_of": payload.get("as_of", as_of.isoformat()), **payload}
        except Exception as e:  # never break the queue UI on an upstream triage bug
            reason = f"practice_triage failed: {type(e).__name__}"
    elif mod is not None:
        reason = "practice_triage has no get_practice_queue()"
    return {"source": "deterministic_fallback", "fallback_reason": reason, **_fallback_practice_queue(as_of)}


# ---------------------------------------------------------------- evidence files (receipt images, PDFs, XML)
@app.get("/api/files/{file_path:path}")
def evidence_file(file_path: str):
    root = PACK.resolve()
    target = (root / file_path).resolve()
    if root not in target.parents or not target.is_file() or target.name.startswith("."):
        raise HTTPException(404, "File not found")
    media = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
    return FileResponse(target, media_type=media)


@app.get("/api/receipts/{file_path:path}")
def receipt_image(file_path: str):
    return evidence_file(file_path)


# ---------------------------------------------------------------- price-list audit
@app.get("/api/security/price-audit")
def security_price_audit():
    report = audit_price_lists()
    lines = []
    for f in report.findings:
        if f.claimed is None or f.verified is None:
            continue
        unit_var = (f.claimed - f.verified).quantize(Decimal("0.01"))
        lines.append(
            {
                "supplier": f.supplier,
                "invoice_id": f.invoice_id,
                "line_description": f.description,
                "agreed_unit_price_gbp": f"{f.verified:.2f}",
                "billed_unit_price_gbp": f"{f.claimed:.2f}",
                "variance_gbp": f"{unit_var:.2f}",
                "status": "overcharge" if unit_var > Decimal("0") else "pass",
                "code": f.code,
                "source_file": f.source_file,
            }
        )
    payload = report.to_dict()
    payload["lines"] = lines
    return payload


# ---------------------------------------------------------------- working papers (.xlsx)
@app.get("/api/exports/working-papers.xlsx")
def export_q3_working_papers():
    ws = get_workspace()
    summary = ws.summary("Q3")
    summary["period"] = "Q3"
    summary["period_key"] = summary["vat_return"]["period_key"]
    summary["vat_return"] = {
        **summary["vat_return"],
        "boxes": [
            {**b, "amount_gbp": str(abs(Decimal(b["amount_gbp"])))} if b["box"] == 5 else b
            for b in summary["vat_return"]["boxes"]
        ],
    }
    summary["exceptions"] = ws.exceptions()
    with tempfile.TemporaryDirectory() as tmp:
        out_path = export_working_papers(summary, Path(tmp) / "Q3-working-papers.xlsx")
        xlsx_bytes = out_path.read_bytes()
    return Response(
        content=xlsx_bytes,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": 'attachment; filename="Q3-working-papers.xlsx"'},
    )


# ---------------------------------------------------------------- post-quantum audit seal (FIPS 204 ML-DSA-65)
_PQC_SEED = b"ALFRD-CLOSEOS-LARKHALL-2026-SEED"


def _build_pqc_ledger() -> PQCAuditLedger:
    ws = get_workspace()
    ledger = PQCAuditLedger.from_seed(_PQC_SEED)
    for ev in ws.audit.events():
        d = ev.to_dict()
        ledger.append_event(ev.action, d, actor=ev.actor)
    summary = ws.summary("Q3")
    ledger.seal_vat_return(
        summary["vat_return"],
        period=summary["vat_return"]["period_key"],
        actor="closeos-engine",
    )
    return ledger


@app.get("/api/audit/pqc-bundle.json")
def audit_pqc_bundle():
    return _build_pqc_ledger().export_offline_bundle()


@app.post("/api/audit/verify-pqc")
def audit_verify_pqc():
    ledger = _build_pqc_ledger()
    bundle = ledger.export_offline_bundle()
    return verify_offline_bundle(bundle, expected_public_key_fingerprint=ledger.public_key_fingerprint)


@app.post("/api/audit/tamper-test")
def audit_tamper_test(event_index: int = Query(0, ge=0)):
    bundle = _build_pqc_ledger().export_offline_bundle()
    try:
        return tamper_test(bundle, event_index)
    except (IndexError, ValueError) as exc:
        raise HTTPException(422, str(exc))


@app.post("/api/audit/sign-off")
def audit_sign_off(body: SignOffBody | None = None):
    ws = get_workspace()
    reviewer = (body.reviewer if body and body.reviewer else "Fiona Keane, ACA (Engagement Partner)")
    note = (body.note if body and body.note else "")
    count, ev = ws.audit.sign_off(reviewer=reviewer, note=note)
    ledger = _build_pqc_ledger()
    bundle = ledger.export_offline_bundle()
    verified = verify_offline_bundle(bundle, expected_public_key_fingerprint=ledger.public_key_fingerprint)
    return {
        "signed_off_by": reviewer,
        "events_signed": count,
        "total_events": len(ws.audit),
        "pqc_verified": bool(verified.get("valid")),
        "audit_event": ev.to_dict(),
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
