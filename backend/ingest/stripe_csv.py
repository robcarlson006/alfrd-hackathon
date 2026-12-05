"""Stripe payout-reconciliation and balance-change-from-activity CSV parsers."""

from __future__ import annotations

import csv
from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

from .common import IngestError, RecordMixin, parse_money, rel_source, sha256_hex

ACTIVITY_COLUMNS = ("available_on", "balance_transaction_id", "created", "currency", "description",
                    "fee", "gross", "net", "reporting_category")
PAYOUT_COLUMNS = ("automatic_payout_effective_at", "automatic_payout_id") + ACTIVITY_COLUMNS


@dataclass(frozen=True)
class StripeTransaction(RecordMixin):
    id: str
    report_type: str  # "payout_reconciliation" | "activity"
    balance_transaction_id: str
    payout_id: str | None
    payout_effective_at: datetime | None
    available_on: datetime
    created: datetime
    currency: str
    description: str
    reporting_category: str
    gross: Decimal
    fee: Decimal
    net: Decimal
    direction: str
    net_check_ok: bool
    source_file: str
    source_row: int
    raw_hash: str
    warnings: tuple[str, ...] = field(default_factory=tuple)


def _ts(raw: str, fld: str, src: str, row: int) -> datetime:
    try:
        return datetime.strptime(raw.strip(), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
    except ValueError as exc:
        raise IngestError(f"{fld}: bad timestamp {raw!r}", src, row) from exc


def parse_stripe_csv(path: Path | str) -> list[StripeTransaction]:
    """Auto-detects payout reconciliation vs activity reports from the header."""
    path = Path(path)
    src = rel_source(path)
    raw_lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not raw_lines:
        raise IngestError("empty Stripe CSV", src)
    header = tuple(h.strip() for h in next(csv.reader([raw_lines[0]])))
    if header == PAYOUT_COLUMNS:
        report_type = "payout_reconciliation"
    elif header == ACTIVITY_COLUMNS:
        report_type = "activity"
    else:
        raise IngestError(f"unrecognised Stripe header {list(header)}", src, 1)

    out: list[StripeTransaction] = []
    for idx, line in enumerate(raw_lines[1:], start=2):
        if not line.strip():
            continue
        row = next(csv.reader([line]))
        if len(row) != len(header):
            raise IngestError(f"expected {len(header)} columns, got {len(row)}", src, idx)
        d = dict(zip(header, (c.strip() for c in row)))
        gross = parse_money(d["gross"], field="gross", source_file=src, source_row=idx)
        fee = parse_money(d["fee"], field="fee", source_file=src, source_row=idx)
        net = parse_money(d["net"], field="net", source_file=src, source_row=idx)
        if gross is None or fee is None or net is None:
            raise IngestError("gross/fee/net are required", src, idx)
        ok = gross - fee == net
        payout_id = d.get("automatic_payout_id") or None
        out.append(StripeTransaction(
            id=f"stripe-{d['balance_transaction_id']}",
            report_type=report_type,
            balance_transaction_id=d["balance_transaction_id"],
            payout_id=payout_id,
            payout_effective_at=_ts(d["automatic_payout_effective_at"], "automatic_payout_effective_at", src, idx)
            if d.get("automatic_payout_effective_at") else None,
            available_on=_ts(d["available_on"], "available_on", src, idx),
            created=_ts(d["created"], "created", src, idx),
            currency=d["currency"].upper(),
            description=d["description"],
            reporting_category=d["reporting_category"],
            gross=gross, fee=fee, net=net,
            direction="in" if net >= 0 else "out",
            net_check_ok=ok,
            source_file=src, source_row=idx, raw_hash=sha256_hex(line),
            warnings=() if ok else (f"gross - fee != net ({gross} - {fee} != {net})",),
        ))
    return out


def payout_totals(records: list[StripeTransaction]) -> dict[str, dict[str, Decimal]]:
    """Exact Decimal net totals per (payout_id, currency) for payout-reconciliation rows."""
    totals: dict[str, dict[str, Decimal]] = {}
    for r in records:
        if r.payout_id is None:
            continue
        bucket = totals.setdefault(r.payout_id, {})
        bucket[r.currency] = bucket.get(r.currency, Decimal("0.00")) + r.net
    return totals
