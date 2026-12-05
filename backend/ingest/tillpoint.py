"""TillPoint 'Item Details' CSV parser (pound-symbol amounts, DD/MM/YYYY dates)."""

from __future__ import annotations

import csv
from dataclasses import dataclass, field
from datetime import date, datetime, time
from decimal import Decimal
from pathlib import Path

from .common import IngestError, RecordMixin, parse_ddmmyyyy, parse_decimal, parse_money, rel_source, sha256_hex

REQUIRED = ("Date", "Time", "Time Zone", "Category", "Item", "Qty", "Gross Sales", "Discounts",
            "Net Sales", "Tax", "Transaction ID", "Payment ID")


@dataclass(frozen=True)
class TillItem(RecordMixin):
    id: str
    date: date
    time: time
    time_zone: str
    category: str
    item: str
    qty: Decimal
    sku: str
    gross_sales: Decimal
    discounts: Decimal
    net_sales: Decimal
    tax: Decimal | None
    transaction_id: str
    payment_id: str
    event_type: str
    location: str
    dining_option: str
    channel: str
    card_brand: str
    pan_suffix: str
    currency: str
    source_file: str
    source_row: int
    raw_hash: str
    warnings: tuple[str, ...] = field(default_factory=tuple)


def parse_tillpoint_csv(path: Path | str) -> list[TillItem]:
    path = Path(path)
    src = rel_source(path)
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines:
        raise IngestError("empty TillPoint CSV", src)
    header = [h.strip() for h in next(csv.reader([lines[0]]))]
    missing = [c for c in REQUIRED if c not in header]
    if missing:
        raise IngestError(f"TillPoint header missing {missing}", src, 1)

    out: list[TillItem] = []
    for idx, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        row = next(csv.reader([line]))
        if len(row) != len(header):
            raise IngestError(f"expected {len(header)} columns, got {len(row)}", src, idx)
        d = dict(zip(header, (c.strip() for c in row)))
        m = lambda k: parse_money(d[k], field=k, source_file=src, source_row=idx)  # noqa: E731
        gross, disc, net = m("Gross Sales"), m("Discounts"), m("Net Sales")
        if gross is None or net is None:
            raise IngestError("Gross Sales and Net Sales are required", src, idx)
        disc = disc if disc is not None else Decimal("0.00")
        qty = parse_decimal(d["Qty"], field="Qty", source_file=src, source_row=idx)
        if qty is None:
            raise IngestError("Qty is required", src, idx)
        warnings = []
        # TillPoint reports discounts as non-positive or positive depending on export; accept both.
        if gross - abs(disc) != net:
            warnings.append(f"gross - discounts != net ({gross} - {abs(disc)} != {net})")
        try:
            t = datetime.strptime(d["Time"], "%H:%M:%S").time()
        except ValueError as exc:
            raise IngestError(f"Time: bad value {d['Time']!r}", src, idx) from exc
        currency = "GBP" if "£" in d["Gross Sales"] or "£" in d["Net Sales"] else "UNKNOWN"
        out.append(TillItem(
            id=f"till-{d['Transaction ID']}-{idx:04d}",
            date=parse_ddmmyyyy(d["Date"], source_file=src, source_row=idx), time=t,
            time_zone=d["Time Zone"], category=d["Category"], item=d["Item"], qty=qty,
            sku=d.get("SKU", ""), gross_sales=gross, discounts=disc, net_sales=net,
            tax=m("Tax"), transaction_id=d["Transaction ID"], payment_id=d["Payment ID"],
            event_type=d.get("Event Type", ""), location=d.get("Location", ""),
            dining_option=d.get("Dining Option", ""), channel=d.get("Channel", ""),
            card_brand=d.get("Card Brand", ""), pan_suffix=d.get("PAN Suffix", ""),
            currency=currency, source_file=src, source_row=idx, raw_hash=sha256_hex(line),
            warnings=tuple(warnings),
        ))
    return out
