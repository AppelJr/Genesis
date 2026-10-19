"""TaskEnvelope: the unit Genesis creates. Digest-stable, mutation-sensitive."""
from __future__ import annotations
import hashlib, json
from dataclasses import dataclass, asdict
from typing import Any

def _canon(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

@dataclass
class TaskEnvelope:
    envelope_id: str
    ts: str
    actor: str
    intent: str
    target: str
    constraints: dict
    parent_hash: str
    def digest(self) -> str:
        return hashlib.sha256(_canon(asdict(self)).encode()).hexdigest()
    def to_json(self) -> str:
        d = asdict(self); d["digest"] = self.digest()
        return json.dumps(d, indent=2)
