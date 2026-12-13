"""Immutable Genesis task envelope.

The digest is integrity evidence, not authorization. GateOne remains the
authority that verifies the actor signature and issues execution permission.
"""
from __future__ import annotations

import hashlib
import json
import math
from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType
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
    return json.dumps(
        obj,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    )


def _freeze(value: Any) -> Any:
    if isinstance(value, Mapping):
        frozen = {}
        for key, item in value.items():
            if not isinstance(key, str) or not key:
                raise ValueError("constraint mapping keys must be non-empty strings")
            frozen[key] = _freeze(item)
        return MappingProxyType(frozen)
    if isinstance(value, (list, tuple)):
        return tuple(_freeze(item) for item in value)
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float) and math.isfinite(value):
        return value
    raise ValueError(f"constraints contain a non-JSON value: {type(value).__name__}")


def _thaw(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {key: _thaw(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [_thaw(item) for item in value]
    return value


@dataclass(frozen=True)
class TaskEnvelope:
    envelope_id: str
    ts: str
    actor: str
    intent: str
    target: str
    constraints: Mapping[str, Any]
    parent_hash: str
    # Optional binding fields — presence does not equal verification;
    # decide_route / GateOne perform actual checks.
    approval_id: str | None = None
    signature_b64: str | None = None

    def __post_init__(self) -> None:
        for field_name in ("envelope_id", "ts", "actor", "intent", "target", "parent_hash"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} required")
        if not isinstance(self.constraints, Mapping):
            raise ValueError("constraints must be a mapping")
        if len(self.parent_hash) != 64:
            raise ValueError("parent_hash must be 64-hex SHA-256")
        try:
            bytes.fromhex(self.parent_hash)
        except ValueError as exc:
            raise ValueError("parent_hash must be 64-hex SHA-256") from exc
        object.__setattr__(self, "constraints", _freeze(self.constraints))

    def _body(self) -> dict[str, Any]:
        return {
            "envelope_id": self.envelope_id,
            "ts": self.ts,
            "actor": self.actor,
            "intent": self.intent,
            "target": self.target,
            "constraints": _thaw(self.constraints),
            "parent_hash": self.parent_hash,
            "approval_id": self.approval_id,
            "signature_b64": self.signature_b64,
        }

    def digest(self) -> str:
        return hashlib.sha256(_canon(self._body()).encode("utf-8")).hexdigest()

    def to_dict(self) -> dict[str, Any]:
        document = self._body()
        document["digest"] = self.digest()
        return document

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True, ensure_ascii=False)
