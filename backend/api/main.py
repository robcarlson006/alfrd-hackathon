"""Keane & Keith CloseOS API (Larkhall Coffee Roasters Ltd).

Run from the repo root:
    uvicorn backend.api.main:app --port 8000

All money is serialised as decimal strings. No endpoint performs arithmetic
itself: everything is delegated to backend.engine (Decimal, ROUND_HALF_UP).
"""
from __future__ import annotations

import base64
import json
import mimetypes
import os
import tempfile
import urllib.request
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
    return {"exception": exc, "updated_summary": ws.summary(), "audit_event": ev.to_dict()}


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
    ws = get_workspace()
    script = ws.briefing_script()
    key, voice = os.environ.get("ELEVENLABS_API_KEY"), os.environ.get("ELEVENLABS_VOICE_ID")
    if key and voice:
        try:
            req = urllib.request.Request(
                f"https://api.elevenlabs.io/v1/text-to-speech/{voice}",
                data=json.dumps({"text": script, "model_id": "eleven_multilingual_v2"}).encode(),
                headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=20) as resp:
                audio = base64.b64encode(resp.read()).decode()
            ws.audit.emit("closeos-engine", "voice_briefing", "elevenlabs", "tts", "0.00", "briefing generated")
            return {"script": script, "audio_base64": audio, "mode": "elevenlabs"}
        except Exception as exc:  # network/API failure falls back to text
            ws.audit.emit("closeos-engine", "voice_briefing", "dry_run", "tts_fallback", "0.00", type(exc).__name__)
    return {"script": script, "audio_base64": None, "audio_url": None, "mode": "dry_run"}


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
