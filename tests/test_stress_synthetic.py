"""Seeded synthetic stress tests: generate random bank/Stripe/till exports, push them through
the real parsers, and fire random API traffic. Driven by scripts/stress_loop.py.

    STRESS_SEED=42 STRESS_CASES=200 python -m pytest tests/test_stress_synthetic.py -q

Every case id carries the seed, so a failure is reproducible with the same STRESS_SEED.
"""
from __future__ import annotations

import csv
import io
import json
import os
import random
import sys
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient  # noqa: E402

from backend.api.main import app  # noqa: E402
from backend.engine.workspace import reset_workspace  # noqa: E402
from backend.ingest.bank_lloyds import LLOYDS_COLUMNS, TYPE_CHANNEL, parse_lloyds_csv  # noqa: E402
from backend.ingest.common import IngestError, parse_money  # noqa: E402
from backend.ingest.stripe_csv import PAYOUT_COLUMNS, parse_stripe_csv, payout_totals  # noqa: E402
from backend.ingest.tillpoint import parse_tillpoint_csv  # noqa: E402

SEED = int(os.environ.get("STRESS_SEED", "1234"))
CASES = int(os.environ.get("STRESS_CASES", "25"))
IDS = [f"seed{SEED}-case{i}" for i in range(CASES)]
TILL_HEADER = (ROOT / "data/keane-keith-pack/clients/larkhall/till/items-2026-09-01-2026-09-30.csv") \
    .read_text(encoding="utf-8-sig").splitlines()[0].split(",")
# No digits or hyphens, so the reference regex can only ever match the ref we append.
NAMES = ["PILGRIM COFFEE HOUSE", "VOLT & CO", "CAFÉ NOIR", "O'BRIEN, SONS", "BLUEBELL £ IMPORTS", "CORNER CUP"]


def rng_for(case: int, salt: str) -> random.Random:
    return random.Random(f"{SEED}:{case}:{salt}")


def pence(rng: random.Random, lo: int, hi: int) -> Decimal:
    return Decimal(rng.randint(lo, hi)) / 100


def to_csv(rows: list[list[str]]) -> str:
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\r\n").writerows(rows)
    return buf.getvalue()


# ------------------------------------------------------------------ generators
def gen_lloyds(rng: random.Random, n: int) -> tuple[list[list[str]], list[Decimal], list[str | None], Decimal]:
    opening = pence(rng, -500_000, 5_000_000)
    bal, day = opening, date(2026, 1, 1)
    rows, amounts, refs = [list(LLOYDS_COLUMNS)], [], []
    for _ in range(n):
        amt = pence(rng, 1, 2_000_000)
        signed = amt if rng.random() < 0.5 else -amt
        bal += signed
        day += timedelta(days=rng.randint(0, 3))
        ref = f"{rng.choice(['LCR', 'BE', 'MGC'])}-{rng.randint(1000, 9999)}" if rng.random() < 0.6 else None
        desc = rng.choice(NAMES) + (f" {ref}" if ref else "")
        debit, credit = ("", f"{amt}") if signed > 0 else (f"{amt}", "")
        rows.append([day.strftime("%d/%m/%Y"), rng.choice(list(TYPE_CHANNEL)), "12-34-56", "12345678",
                     desc, debit, credit, f"{bal}"])
        amounts.append(signed)
        refs.append(ref)
    return rows, amounts, refs, opening


def gen_stripe(rng: random.Random, n: int) -> tuple[list[list[str]], dict[str, Decimal]]:
    rows, totals = [list(PAYOUT_COLUMNS)], {}
    for i in range(n):
        po = f"po_{rng.randint(1, 4)}"
        gross = pence(rng, 100, 50_000) * (-1 if rng.random() < 0.1 else 1)
        fee = pence(rng, 0, 300)
        net = gross - fee
        totals[po] = totals.get(po, Decimal("0.00")) + net
        rows.append(["2026-09-04 00:00:00", po, "2026-09-04 00:00:00", f"txn_{i}", "2026-08-28 11:03:04", "gbp",
                     f"Order #LK-{i}, bundle", f"{fee}", f"{gross}", f"{net}",
                     "refund" if gross < 0 else "charge"])
    return rows, totals


def gen_till(rng: random.Random, n: int) -> tuple[list[list[str]], Decimal]:
    rows, total = [TILL_HEADER], Decimal("0.00")
    for i in range(n):
        gross = pence(rng, 100, 10_000)
        disc = pence(rng, 0, int(gross * 100))
        net = gross - disc
        total += net
        cells = dict.fromkeys(TILL_HEADER, "")
        cells.update({"Date": "05/09/2026", "Time": f"{rng.randint(0, 23):02d}:{rng.randint(0, 59):02d}:00",
                      "Time Zone": "Europe/London", "Category": "Hot Drinks", "Item": "Flat White",
                      "Qty": str(rng.randint(1, 9)), "Gross Sales": f"£{gross}",
                      "Discounts": rng.choice([f"£{disc}", f"-£{disc}"]), "Net Sales": f"£{net}",
                      "Transaction ID": f"TP-{i}", "Payment ID": f"PAY-{i}"})
        rows.append([cells[h] for h in TILL_HEADER])
    return rows, total


def write(tmp_path: Path, name: str, text: str, encoding: str = "utf-8-sig") -> Path:
    p = tmp_path / name
    p.write_bytes(text.encode(encoding))
    return p


def fuzz(rng: random.Random, text: str, edits: int) -> str:
    chars = list(text)
    for _ in range(edits):
        i = rng.randrange(len(chars))
        op = rng.random()
        if op < 0.4:
            chars[i] = rng.choice(',"\r\n0123456789.-£()abcXYZ ')
        elif op < 0.7:
            del chars[i]
        else:
            chars.insert(i, rng.choice(',"\n9.-'))
    return "".join(chars)


# ------------------------------------------------------------------ parser tests
@pytest.mark.parametrize("case", range(CASES), ids=IDS)
def test_lloyds_roundtrip(tmp_path, case):
    rng = rng_for(case, "lloyds")
    rows, amounts, refs, opening = gen_lloyds(rng, rng.randint(1, 300))
    recs = parse_lloyds_csv(write(tmp_path, "bank.csv", to_csv(rows), rng.choice(["utf-8-sig", "cp1252"])))
    assert [r.amount_gbp for r in recs] == amounts
    assert [r.reference for r in recs] == refs
    assert recs[-1].balance_gbp - opening == sum(amounts)
    assert all(r.balance_continuity_ok for r in recs[1:]) and not any(r.warnings for r in recs)
    assert len({r.raw_hash for r in recs}) == len(recs)  # balance moves every row, so rows are unique


@pytest.mark.parametrize("case", range(CASES), ids=IDS)
def test_lloyds_discontinuity_is_flagged(tmp_path, case):
    rng = rng_for(case, "lloyds-gap")
    rows, *_ = gen_lloyds(rng, rng.randint(3, 100))
    k = rng.randint(2, len(rows) - 1)
    rows[k][7] = str(Decimal(rows[k][7]) + Decimal("0.01"))
    recs = parse_lloyds_csv(write(tmp_path, "bank.csv", to_csv(rows)))
    flagged = {i for i, r in enumerate(recs, start=1) if r.warnings}
    assert flagged == {k, k + 1} & set(range(2, len(rows)))


BAD_LLOYDS = {
    "both_sides": lambda r: r.__setitem__(6, "1.00") if r[5] else r.__setitem__(5, "1.00"),
    "no_side": lambda r: (r.__setitem__(5, ""), r.__setitem__(6, "")),
    "three_dp": lambda r: r.__setitem__(7, "1.005"),
    "bad_date": lambda r: r.__setitem__(0, "31/02/2026"),
    "extra_col": lambda r: r.append("x"),
    "negative": lambda r: r.__setitem__(5, "-5.00") if r[5] else r.__setitem__(6, "-5.00"),
    "garbage": lambda r: r.__setitem__(7, "12abc"),
}


@pytest.mark.parametrize("kind", sorted(BAD_LLOYDS))
@pytest.mark.parametrize("case", range(min(CASES, 5)), ids=IDS[:5])
def test_lloyds_rejects_malformed(tmp_path, case, kind):
    rng = rng_for(case, f"lloyds-bad-{kind}")
    rows, *_ = gen_lloyds(rng, rng.randint(1, 50))
    BAD_LLOYDS[kind](rows[rng.randint(1, len(rows) - 1)])
    with pytest.raises(IngestError):
        parse_lloyds_csv(write(tmp_path, "bank.csv", to_csv(rows)))


@pytest.mark.parametrize("case", range(CASES), ids=IDS)
def test_parsers_never_crash_on_fuzzed_input(tmp_path, case):
    """Corrupted exports must either parse or raise IngestError — never an unhandled exception."""
    rng = rng_for(case, "fuzz")
    sources = [
        (parse_lloyds_csv, to_csv(gen_lloyds(rng, 20)[0])),
        (parse_stripe_csv, to_csv(gen_stripe(rng, 20)[0])),
        (parse_tillpoint_csv, to_csv(gen_till(rng, 20)[0])),
    ]
    for parse, text in sources:
        p = write(tmp_path, "fuzz.csv", fuzz(rng, text, rng.randint(1, 8)))
        try:
            parse(p)
        except IngestError:
            pass


@pytest.mark.parametrize("case", range(CASES), ids=IDS)
def test_stripe_payout_totals(tmp_path, case):
    rng = rng_for(case, "stripe")
    rows, totals = gen_stripe(rng, rng.randint(1, 200))
    bad = rng.randint(1, len(rows) - 1) if rng.random() < 0.5 else None
    if bad:
        rows[bad][9] = str(Decimal(rows[bad][9]) + Decimal("0.01"))
        totals[rows[bad][1]] += Decimal("0.01")
    recs = parse_stripe_csv(write(tmp_path, "payout.csv", to_csv(rows)))
    assert {po: v["GBP"] for po, v in payout_totals(recs).items()} == totals
    assert [i for i, r in enumerate(recs, start=1) if not r.net_check_ok] == ([bad] if bad else [])


@pytest.mark.parametrize("case", range(CASES), ids=IDS)
def test_tillpoint_totals(tmp_path, case):
    rng = rng_for(case, "till")
    rows, total = gen_till(rng, rng.randint(1, 200))
    recs = parse_tillpoint_csv(write(tmp_path, "till.csv", to_csv(rows)))
    assert sum(r.net_sales for r in recs) == total
    assert all(r.currency == "GBP" and not r.warnings for r in recs)


@pytest.mark.parametrize("case", range(CASES), ids=IDS)
def test_money_formats_roundtrip(case):
    rng = rng_for(case, "money")
    for _ in range(200):
        v = pence(rng, -10_000_000_00, 10_000_000_00)
        a = f"{abs(v):,.2f}"
        variants = [f"{v}", f"£{a}" if v >= 0 else f"-£{a}", f"({a})" if v < 0 else a]
        for raw in variants:
            assert parse_money(raw) == v, raw


# ------------------------------------------------------------------ API traffic
def find_floats(obj) -> bool:
    if isinstance(obj, float):
        return True
    if isinstance(obj, dict):
        return any(find_floats(v) for v in obj.values())
    if isinstance(obj, list):
        return any(find_floats(v) for v in obj)
    return False


@pytest.fixture
def client(monkeypatch):
    for k in ("ELEVENLABS_API_KEY", "ELEVENLABS_VOICE_ID", "N8N_WEBHOOK_URL"):
        monkeypatch.delenv(k, raising=False)  # keep integrations in dry_run: no network
    reset_workspace()
    yield TestClient(app, raise_server_exceptions=False)
    reset_workspace()


def _random_request(rng: random.Random, exc_ids: list[str]) -> tuple[str, str, dict | None, set[int]]:
    period = rng.choice(["Q2", "Q3", "Q3", "Q4"])
    bad_period = period == "Q4"
    pick = rng.randrange(4)
    if pick == 0:
        box = rng.randint(-2, 12)
        want = {422} if bad_period else ({200} if 1 <= box <= 9 else {404})
        return "GET", f"/api/close/vat-box/{box}?period={period}", None, want
    if pick == 1:
        exc = rng.choice(exc_ids + ["EXC-NOPE", "x" * 50])
        decision = rng.choice(["approve", "flag", "chase", "delete"])
        want = {422} if decision == "delete" else ({200} if exc in exc_ids else {404})
        return "POST", f"/api/exceptions/{exc}/decide", {"decision": decision, "note": "stress"}, want
    if pick == 2:
        body = {"monthly_kg": rng.randint(-100, 25_000),
                "price_per_kg": rng.choice(["16.50", "0", "999.99", "abc", "1e5", 1.5, 12]),
                "payment_terms_days": rng.randint(-5, 130), "upfront_deposit_pct": rng.randint(-5, 105),
                "credit_facility_gbp": rng.choice(["0", "5000.00", "-1", 2500])}
        return "POST", "/api/advise/steamline-sim", body, {200, 422}
    return "GET", f"/api/close/summary?period={period}", None, {422} if bad_period else {200}


@pytest.mark.parametrize("case", range(CASES), ids=IDS)
def test_random_api_traffic(client, case):
    rng = rng_for(case, "api")
    baseline = client.get("/api/close/summary?period=Q2").text
    exc_ids = [e["id"] for e in client.get("/api/exceptions").json()]
    for _ in range(rng.randint(5, 25)):
        method, url, body, want = _random_request(rng, exc_ids)
        r = client.request(method, url, json=body)
        assert r.status_code in want, f"{method} {url} {body} -> {r.status_code}: {r.text[:300]}"
        if r.status_code == 200:
            assert not find_floats(json.loads(r.text)), f"float in {method} {url}"
    assert client.get("/api/close/summary?period=Q3").text == client.get("/api/close/summary?period=Q3").text
    reset_workspace()
    assert client.get("/api/close/summary?period=Q2").text == baseline, "reset_workspace did not restore Q2"
