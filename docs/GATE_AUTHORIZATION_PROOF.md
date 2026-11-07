# Gate Authorization Proof (Genesis boundary)

Genesis routes. It does not invent authority.

## Rule

A route request is valid only when accompanied by a **Gate-issued authorization proof** that verifies under schema:

`sovereignty.gate.authorization_proof.v1`

The following is **not** authority and must be rejected:

```json
{"decision": "OWNER_AUTHORIZED", "policy_hash": "sha256:..."}
```

## Required claims (signed)

- proof_id
- owner_id
- device_id (optional)
- task_id
- scope[]
- decision
- policy_hash
- policy_version
- reason_code
- evidence_sequence (optional SCAR binding)
- issued_at / expires_at

## Studio implementation

See `AppelJr/Sovereignty-AI-Studio_v1.0.1` branch
`agent/gate-auth-proof-hardening-20261107`:

- `backend/coordination/authorization_proof.py`
- `backend/coordination/genesis_adapter.py` (fail-closed verify)
- adversarial tests for forge / tamper / expiry / task mismatch / scope escalation

## Gate issuer

See `AppelJr/Sovereignty-AI-Gate` branch
`agent/gate-auth-proof-hardening-20261107`:

- `RFC/authorization_proof.py` — `issue_gate_authorization_proof` / `decision_to_proof`

## Key material

Environment: `SOVEREIGN_GATE_PROOF_KEY` (shared verification secret for HMAC local mode).
Production path may replace HMAC with ML-DSA-65 without changing the claim schema.
