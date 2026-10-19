"""SCAR ledger core for Genesis. Append-only, hash-chained, fail-closed.

Integrity rule: event_hash covers the COMPLETE event body
(seq, ts, kind, actor, payload, prev). Metadata tampering is detectable.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any

GENESIS_PREV = "0" * 64
SEED_STRING = "sovereignty-one:genesis:origin-layer:v0"
SEED_DIGEST = hashlib.sha256(SEED_STRING.encode()).hexdigest()


def _canon(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def event_hash(prev: str, seq: int, ts: str, kind: str, actor: str, payload: dict) -> str:
    """Hash prev + canonical full event body (no event_hash field)."""
    body = {
        "seq": seq,
        "ts": ts,
        "kind": kind,
        "actor": actor,
        "payload": payload,
        "prev": prev,
    }
    return hashlib.sha256((prev + _canon(body)).encode()).hexdigest()


@dataclass(frozen=True)
class ScarEvent:
    seq: int
    ts: str
    kind: str
    actor: str
    payload: dict
    prev: str
    event_hash: str

    def to_dict(self) -> dict:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)


class ChainBreak(Exception):
    pass


class ScarLedger:
    """In-memory chain with optional durable append under events_dir.

    Durability: when events_dir is set, each append writes
    events_dir / f"{seq:08d}.json". verify() re-reads nothing from disk
    by default; callers may rehydrate via load_from_dir().
    """

    def __init__(self, events_dir: str | Path | None = None) -> None:
        self._events: list[ScarEvent] = []
        self._prev = GENESIS_PREV
        self._events_dir = Path(events_dir) if events_dir else None
        if self._events_dir is not None:
            self._events_dir.mkdir(parents=True, exist_ok=True)

    def append(self, kind: str, actor: str, payload: dict, ts: str) -> ScarEvent:
        if not kind or not isinstance(kind, str):
            raise ValueError("kind required")
        if not actor or not isinstance(actor, str):
            raise ValueError("actor required")
        if not isinstance(payload, dict):
            raise ValueError("payload must be dict")
        if not ts or not isinstance(ts, str):
            raise ValueError("ts required")

        seq = len(self._events)
        eh = event_hash(self._prev, seq, ts, kind, actor, payload)
        ev = ScarEvent(
            seq=seq,
            ts=ts,
            kind=kind,
            actor=actor,
            payload=payload,
            prev=self._prev,
            event_hash=eh,
        )
        self._events.append(ev)
        self._prev = eh

        if self._events_dir is not None:
            path = self._events_dir / f"{seq:08d}.json"
            path.write_text(ev.to_json() + "\n", encoding="utf-8")

        return ev

    def verify(self) -> None:
        prev = GENESIS_PREV
        for i, ev in enumerate(self._events):
            if ev.seq != i:
                raise ChainBreak(f"seq gap: expected {i}, got {ev.seq}")
            if ev.prev != prev:
                raise ChainBreak(f"seq {ev.seq}: prev mismatch")
            expected = event_hash(ev.prev, ev.seq, ev.ts, ev.kind, ev.actor, ev.payload)
            if expected != ev.event_hash:
                raise ChainBreak(f"seq {ev.seq}: hash mismatch (metadata or payload tampered)")
            prev = ev.event_hash

    def latest(self) -> ScarEvent | None:
        return self._events[-1] if self._events else None

    def __len__(self) -> int:
        return len(self._events)

    @classmethod
    def load_from_dir(cls, events_dir: str | Path) -> "ScarLedger":
        ledger = cls(events_dir=events_dir)
        paths = sorted(Path(events_dir).glob("*.json"))
        for p in paths:
            data = json.loads(p.read_text(encoding="utf-8"))
            ev = ScarEvent(
                seq=int(data["seq"]),
                ts=str(data["ts"]),
                kind=str(data["kind"]),
                actor=str(data["actor"]),
                payload=dict(data["payload"]),
                prev=str(data["prev"]),
                event_hash=str(data["event_hash"]),
            )
            ledger._events.append(ev)
            ledger._prev = ev.event_hash
        ledger.verify()
        return ledger
