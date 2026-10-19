"""SCAR ledger core for Genesis. Append-only, hash-chained. Fail-closed."""
from __future__ import annotations
import hashlib, json
from dataclasses import dataclass, asdict
from typing import Any

GENESIS_HASH = "0" * 64

def _canon(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

def event_hash(prev: str, payload: dict) -> str:
    return hashlib.sha256((prev + _canon(payload)).encode()).hexdigest()

@dataclass
class ScarEvent:
    seq: int
    ts: str
    kind: str
    actor: str
    payload: dict
    prev: str
    event_hash: str
    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2)

class ScarLedger:
    def __init__(self) -> None:
        self._events: list[ScarEvent] = []
        self._prev = GENESIS_HASH
    def append(self, kind: str, actor: str, payload: dict, ts: str) -> ScarEvent:
        eh = event_hash(self._prev, payload)
        ev = ScarEvent(seq=len(self._events), ts=ts, kind=kind, actor=actor, payload=payload, prev=self._prev, event_hash=eh)
        self._events.append(ev); self._prev = eh
        return ev
    def verify(self) -> None:
        prev = GENESIS_HASH
        for ev in self._events:
            if ev.prev != prev: raise ChainBreak(f"seq {ev.seq}: prev mismatch")
            if event_hash(ev.prev, ev.payload) != ev.event_hash: raise ChainBreak(f"seq {ev.seq}: hash mismatch")
            prev = ev.event_hash
    def latest(self) -> ScarEvent | None:
        return self._events[-1] if self._events else None
    def __len__(self) -> int:
        return len(self._events)

class ChainBreak(Exception):
    pass
