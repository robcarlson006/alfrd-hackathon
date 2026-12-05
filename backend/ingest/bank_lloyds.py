"""Lloyds Bank 'Format A' CSV parser (Windows-1252, CRLF)."""

from __future__ import annotations

import csv
import io
import re
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from pathlib import Path

from .common import IngestError, RecordMixin, parse_ddmmyyyy, parse_money, rel_source, sha256_hex

LLOYDS_COLUMNS = (
    "Transaction Date", "Transaction Type", "Sort Code", "Account Number",
    "Transaction Description", "Debit Amount", "Credit Amount", "Balance",
)

TYPE_CHANNEL = {
    "FPI": "faster_payment_in", "FPO": "faster_payment_out", "BGC": "bank_giro_credit",
    "DD": "direct_debit", "SO": "standing_order", "DEB": "debit_card", "CHG": "bank_charge",
    "DEP": "cash_deposit", "CPT": "cash_withdrawal", "PAY": "payment", "TFR": "transfer",
    "BP": "bill_payment", "COR": "correction",
}
_REF_RE = re.compile(r"\b([A-Z]{2,4}-(?:[A-Z]+-)?\d[\d-]*)\b")


@dataclass(frozen=True)
class BankTransaction(RecordMixin):
    id: str
    date: date
    counterparty: str
    channel: str
    direction: str
    gross_gbp: Decimal
    net_gbp: Decimal
    vat_gbp: Decimal | None
    vat_rate: Decimal | None
    uk_rule: str | None
    amount_gbp: Decimal  # signed: credit positive, debit negative
    transaction_type: str
    description: str
    reference: str | None
    sort_code: str
    account_number: str
    balance_gbp: Decimal
    balance_continuity_ok: bool | None
    source_file: str
    source_row: int
    raw_hash: str
    warnings: tuple[str, ...] = field(default_factory=tuple)


def _decode(raw: bytes) -> str:
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252")


def parse_lloyds_csv(path: Path | str, *, id_prefix: str = "bank") -> list[BankTransaction]:
    path = Path(path)
    src = rel_source(path)
    text = _decode(path.read_bytes())
    lines = text.splitlines()
    if not lines:
        raise IngestError("empty Lloyds CSV", src)
    header = next(csv.reader([lines[0]]))
    header = [h.strip() for h in header]
    if tuple(header) != LLOYDS_COLUMNS:
        raise IngestError(f"unexpected Lloyds header {header}", src, 1)

    records: list[BankTransaction] = []
    prev_balance: Decimal | None = None
    for idx, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        row = next(csv.reader(io.StringIO(line)))
        if len(row) != len(LLOYDS_COLUMNS):
            raise IngestError(f"expected {len(LLOYDS_COLUMNS)} columns, got {len(row)}", src, idx)
        d = dict(zip(LLOYDS_COLUMNS, (c.strip() for c in row)))
        debit = parse_money(d["Debit Amount"], field="Debit Amount", source_file=src, source_row=idx)
        credit = parse_money(d["Credit Amount"], field="Credit Amount", source_file=src, source_row=idx)
        balance = parse_money(d["Balance"], field="Balance", source_file=src, source_row=idx)
        if balance is None:
            raise IngestError("missing Balance", src, idx)
        if (debit is None) == (credit is None):
            raise IngestError("exactly one of Debit Amount / Credit Amount must be set", src, idx)
        if (debit is not None and debit < 0) or (credit is not None and credit < 0):
            raise IngestError("negative value in Debit/Credit column", src, idx)
        amount = credit if credit is not None else -debit  # type: ignore[operator]
        continuity = None if prev_balance is None else (prev_balance + amount == balance)
        warnings = () if continuity in (None, True) else (f"balance discontinuity: {prev_balance} + {amount} != {balance}",)
        prev_balance = balance
        desc = d["Transaction Description"]
        ref = _REF_RE.search(desc)
        ttype = d["Transaction Type"].upper()
        records.append(BankTransaction(
            id=f"{id_prefix}-{path.stem}-{idx:04d}",
            date=parse_ddmmyyyy(d["Transaction Date"], field="Transaction Date", source_file=src, source_row=idx),
            counterparty=_REF_RE.sub("", desc).strip(" -") or desc,
            channel=TYPE_CHANNEL.get(ttype, "other"),
            direction="in" if amount > 0 else "out",
            gross_gbp=abs(amount), net_gbp=abs(amount), vat_gbp=None, vat_rate=None, uk_rule=None,
            amount_gbp=amount, transaction_type=ttype, description=desc,
            reference=ref.group(1) if ref else None,
            sort_code=d["Sort Code"], account_number=d["Account Number"],
            balance_gbp=balance, balance_continuity_ok=continuity,
            source_file=src, source_row=idx, raw_hash=sha256_hex(line), warnings=warnings,
        ))
    return records
