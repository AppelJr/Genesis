"""decide_route: GateOne fail-closed router. Malformed/empty/escalated never pass."""
from __future__ import annotations
from dataclasses import dataclass

@dataclass
class RouteDecision:
    envelope_id: str
    route: str
    reason: str

def decide_route(envelope_id: str, intent: str, target: str, constraints: dict) -> RouteDecision:
    if not envelope_id or not isinstance(envelope_id, str):
        return RouteDecision(envelope_id or "", "deny", "malformed: missing envelope_id")
    if not intent or not isinstance(intent, str):
        return RouteDecision(envelope_id, "deny", "malformed: missing intent")
    if not target or not isinstance(target, str):
        return RouteDecision(envelope_id, "deny", "malformed: missing target")
    if not isinstance(constraints, dict):
        return RouteDecision(envelope_id, "deny", "malformed: constraints must be dict")
    if len(constraints) == 0:
        return RouteDecision(envelope_id, "deny", "fail-closed: empty constraints")
    low = intent.lower()
    if "delete" in low and "force" in low:
        return RouteDecision(envelope_id, "human", "force-delete requires human escalation")
    if "main" in target.lower() and "push" in low:
        return RouteDecision(envelope_id, "deny", "direct push to main blocked; PR required")
    return RouteDecision(envelope_id, "devassist", "allowed: constraints present, no escalation trigger")
