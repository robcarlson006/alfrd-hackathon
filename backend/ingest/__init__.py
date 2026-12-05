"""Deterministic Larkhall ingestion: every record carries source_file, source_row and raw_hash.

Money is always decimal.Decimal; floats are never used for monetary values.
"""

from .bank_lloyds import BankTransaction, parse_lloyds_csv
from .common import IngestError, find_duplicate_hashes, parse_money
from .eml import EmailRecord, parse_eml
from .larkhall import IngestBundle, ingest_larkhall, ingest_scope, this_week_new_whatsapp
from .pdf_invoice import parse_invoice_pdf
from .peppol import InvoiceLine, ParsedInvoice, parse_peppol_xml
from .stripe_csv import StripeTransaction, parse_stripe_csv, payout_totals
from .tillpoint import TillItem, parse_tillpoint_csv
from .whatsapp import TranscriptRecord, WhatsAppEvent, new_events_since, parse_transcript, parse_whatsapp_chat

__all__ = [
    "BankTransaction", "EmailRecord", "IngestBundle", "IngestError", "InvoiceLine", "ParsedInvoice",
    "StripeTransaction", "TillItem", "TranscriptRecord", "WhatsAppEvent", "find_duplicate_hashes",
    "ingest_larkhall", "ingest_scope", "new_events_since", "parse_eml", "parse_invoice_pdf",
    "parse_lloyds_csv", "parse_money", "parse_peppol_xml", "parse_stripe_csv", "parse_tillpoint_csv",
    "parse_transcript", "parse_whatsapp_chat", "payout_totals", "this_week_new_whatsapp",
]
