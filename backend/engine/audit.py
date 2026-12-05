"""Append-only AuditEvent log (immutable records, hash-chained)."""
from __future__ import annotations

import hashlib
import json
import threading
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from decimal import Decimal
from types import MappingProxyType

from .money import s


@dataclass(frozen=True)
class AuditEvent:
    event_id: str
    timestamp: str
    actor: str
    action: str
    target_id: str
    rule_or_confidence: str
    delta_gbp: str
    note: str
    prev_hash: str
    hash: str

    def to_dict(self) -> dict:
        return asdict(self)


class AuditLog:
    """Events can be appended and read, never edited or removed."""

    def __init__(self) -> None:
        self._events: list[AuditEvent] = []
        self._lock = threading.Lock()

    def emit(
        self,
        actor: str,
        action: str,
        target_id: str,
        rule_or_confidence: str = "",
        delta_gbp: Decimal | str = "0.00",
        note: str = "",
    ) -> AuditEvent:
        with self._lock:
            prev = self._events[-1].hash if self._events else "GENESIS"
            seq = len(self._events) + 1
            ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
            delta = s(Decimal(delta_gbp)) if not isinstance(delta_gbp, str) else delta_gbp
            body = json.dumps(
                [seq, ts, actor, action, target_id, rule_or_confidence, delta, note, prev], sort_keys=True
            )
            digest = hashlib.sha256(body.encode()).hexdigest()[:20]
            ev = AuditEvent(
                event_id=f"AE-{seq:05d}",
                timestamp=ts,
                actor=actor,
                action=action,
                target_id=target_id,
                rule_or_confidence=rule_or_confidence,
                delta_gbp=delta,
                note=note,
                prev_hash=prev,
                hash=digest,
            )
            self._events.append(ev)
            return ev

    def events(self) -> tuple[AuditEvent, ...]:
        return tuple(self._events)

    def __len__(self) -> int:
        return len(self._events)

    def verify_chain(self) -> bool:
        prev = "GENESIS"
        for ev in self._events:
            if ev.prev_hash != prev:
                return False
            prev = ev.hash
        return True


FROZEN = MappingProxyType  # re-export helper for read-only views
