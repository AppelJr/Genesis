"""TaskEnvelope: the unit Genesis creates.

Frozen after construction. Digest covers the full envelope including
parent_hash. Digest alone is NOT authorization — decide_route requires
explicit approval fields under constraints.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, asdict, field
from typing import Any

REQUIRED_FIELDS = (
    "envelope_id",
    "ts",
    "actor",
    "intent",
    "target",
    "constraints",
    "parent_hash",
)


def _canon(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


@dataclass(frozen=True)
class TaskEnvelope:
    envelope_id: str
    ts: str
    actor: str
    intent: str
    target: str
    constraints: dict
    parent_hash: str
    # Optional binding fields — presence does not equal verification;
    # decide_route / GateOne perform actual checks.
    approval_id: str | None = None
    signature_b64: str | None = None

    def __post_init__(self) -> None:
        if not self.envelope_id or not isinstance(self.envelope_id, str):
            raise ValueError("envelope_id required")
        if not self.ts or not isinstance(self.ts, str):
            raise ValueError("ts required")
        if not self.actor or not isinstance(self.actor, str):
            raise ValueError("actor required")
        if not self.intent or not isinstance(self.intent, str):
            raise ValueError("intent required")
        if not self.target or not isinstance(self.target, str):
            raise ValueError("target required")
        if not isinstance(self.constraints, dict):
            raise ValueError("constraints must be dict")
        if not self.parent_hash or not isinstance(self.parent_hash, str):
            raise ValueError("parent_hash required")
        if len(self.parent_hash) != 64:
            raise ValueError("parent_hash must be 64-hex SHA-256")

    def digest(self) -> str:
        body = {
            "envelope_id": self.envelope_id,
            "ts": self.ts,
            "actor": self.actor,
            "intent": self.intent,
            "target": self.target,
            "constraints": self.constraints,
            "parent_hash": self.parent_hash,
            "approval_id": self.approval_id,
            "signature_b64": self.signature_b64,
        }
        return hashlib.sha256(_canon(body).encode()).hexdigest()

    def to_dict(self) -> dict:
        d = asdict(self)
        d["digest"] = self.digest()
        return d

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)
