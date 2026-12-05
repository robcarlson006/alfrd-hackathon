"""Ingest every supported Larkhall source under clients/, worked-examples/ and this-week/."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from .bank_lloyds import BankTransaction, parse_lloyds_csv
from .common import IngestError, pack_root, rel_source
from .eml import EmailRecord, parse_eml
from .pdf_invoice import parse_invoice_pdf
from .peppol import ParsedInvoice, parse_peppol_xml
from .stripe_csv import StripeTransaction, parse_stripe_csv
from .tillpoint import TillItem, parse_tillpoint_csv
from .whatsapp import TranscriptRecord, WhatsAppEvent, new_events_since, parse_transcript, parse_whatsapp_chat

SCOPES = ("clients", "worked-examples", "this-week")
CLIENT = "larkhall"


@dataclass
class IngestBundle:
    scope: str
    bank: list[BankTransaction] = field(default_factory=list)
    stripe: list[StripeTransaction] = field(default_factory=list)
    till: list[TillItem] = field(default_factory=list)
    e_invoices: list[ParsedInvoice] = field(default_factory=list)
    pdf_invoices: list[ParsedInvoice] = field(default_factory=list)
    emails: list[EmailRecord] = field(default_factory=list)
    whatsapp: list[WhatsAppEvent] = field(default_factory=list)
    transcripts: list[TranscriptRecord] = field(default_factory=list)
    errors: list[dict[str, Any]] = field(default_factory=list)

    def all_records(self) -> list[Any]:
        return [*self.bank, *self.stripe, *self.till, *self.e_invoices, *self.pdf_invoices,
                *self.emails, *self.whatsapp, *self.transcripts]

    def to_dict(self) -> dict[str, Any]:
        keys = ("bank", "stripe", "till", "e_invoices", "pdf_invoices", "emails", "whatsapp", "transcripts")
        out: dict[str, Any] = {"scope": self.scope}
        out.update({k: [r.to_dict() for r in getattr(self, k)] for k in keys})
        out["errors"] = list(self.errors)
        return out


def _collect(bundle: IngestBundle, target: list, paths: list[Path], fn: Callable[[Path], Any]) -> None:
    for p in paths:
        try:
            result = fn(p)
        except IngestError as exc:
            bundle.errors.append({"source_file": rel_source(p), "source_row": exc.source_row, "error": str(exc)})
            continue
        target.extend(result if isinstance(result, list) else [result])


def ingest_scope(scope_dir: Path | str, scope: str | None = None) -> IngestBundle:
    d = Path(scope_dir)
    b = IngestBundle(scope=scope or d.parent.name)
    g = lambda pattern: sorted(d.glob(pattern))  # noqa: E731
    _collect(b, b.bank, g("bank/*.csv"), parse_lloyds_csv)
    _collect(b, b.stripe, g("stripe/*.csv"), parse_stripe_csv)
    _collect(b, b.till, g("till/*.csv"), parse_tillpoint_csv)
    _collect(b, b.e_invoices, g("bills/e-invoices/*.xml"), parse_peppol_xml)
    _collect(b, b.pdf_invoices, g("bills/*.pdf") + g("sales-invoices/*.pdf") + g("exports/Commercial_Invoice*.pdf"),
             parse_invoice_pdf)
    _collect(b, b.emails, g("email/*.eml"), parse_eml)
    _collect(b, b.whatsapp, g("whatsapp/*/_chat.txt"), parse_whatsapp_chat)
    _collect(b, b.transcripts, g("transcripts/*.txt"), parse_transcript)
    return b


def ingest_larkhall(pack_dir: Path | str | None = None, scopes: tuple[str, ...] = SCOPES) -> dict[str, IngestBundle]:
    pack = Path(pack_dir) if pack_dir else pack_root()
    return {s: ingest_scope(pack / s / CLIENT, s) for s in scopes if (pack / s / CLIENT).is_dir()}


def this_week_new_whatsapp(bundles: dict[str, IngestBundle]) -> list[WhatsAppEvent]:
    """Events in the this-week re-export that were not already in the client-folder export."""
    base = bundles.get("clients")
    week = bundles.get("this-week")
    if week is None:
        return []
    return new_events_since(base.whatsapp if base else [], week.whatsapp)
