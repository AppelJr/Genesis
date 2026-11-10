# Genesis → GateOne Adapter Contract

**Contract status:** adapter implemented in [AppelJr/gateone PR #16](https://github.com/AppelJr/gateone/pull/16), with production trust-provider composition still blocked.

## Authority boundary

- Genesis creates and hashes `TaskEnvelope` data and proposes routing.
- Genesis route decisions and approval fields are claims to validate, never authorization.
- GateOne alone issues the final `AuthorizationDecision` through `SovereignAuthority.authorize_operation`.
- The adapter is implemented at `src/sia/genesis_adapter.py` in GateOne.
- The adapter never executes tools or grants authority on its own.
- All cryptographic and stateful trust hooks are mandatory constructor arguments. There are no permissive defaults.

## Field mapping and validation

| Genesis field | GateOne binding |
|---|---|
| `envelope_id` | Provenance metadata on the Gate `OperationRequest` |
| `ts` | Timezone-aware creation time; bounded freshness and future skew |
| `actor` | Must equal Gate requester and verified identity |
| `intent` | Must equal the explicit `genesis_intent` on the Gate request |
| `target` | Must equal `OperationRequest.resource_id` |
| `constraints.scope` | Must be a subset of the Gate capability scopes and pass Gate operation checks |
| `constraints.approval_id` | Checked by the injected Gate approval verifier against actor, target, intent, and envelope digest |
| `constraints.expires_at` | Timezone-aware; expired envelopes are denied |
| `constraints.policy_epoch` | Checked by the injected active-policy-epoch verifier |
| `parent_hash` | Checked by the injected Genesis parent-chain verifier |
| `signature_b64` | Checked by the injected cryptographic signature verifier over the canonical SHA-256 digest |
| `envelope_id` + digest | Checked and atomically reserved by the injected replay guard |

The adapter recomputes the Genesis canonical JSON SHA-256 digest using sorted keys, compact separators, UTF-8, and unprefixed lowercase hexadecimal. It then binds the validated provenance to the Gate request and delegates the actual decision to GateOne.

## Mandatory production trust providers

The GateOne composition root must supply real implementations for:

1. `signature_verifier(actor, digest_bytes, signature_b64)` — validates the actor's cryptographic signature against an owner-authorized identity/key registry.
2. `parent_hash_verifier(parent_hash)` — validates the referenced parent against the authoritative Genesis/SCAR chain.
3. `policy_epoch_verifier(epoch)` — verifies the epoch is the currently active policy epoch.
4. `approval_verifier(approval_id, actor, target, intent, digest)` — proves the approval ID was issued by Gate and is bound to this exact request.
5. `replay_guard(envelope_id, digest)` — atomically rejects previously consumed envelopes and reserves first use.
6. `evidence_recorder(event)` — durably records pre-Gate denials in the authoritative SCAR/evidence store.

If any hook is absent, errors, or returns anything other than literal `True`, the adapter denies. The Gate's own identity, capability, and policy checks still run independently after envelope validation.

## Current production status

The adapter and adversarial unit tests exist in GateOne PR #16. The required production trust-provider implementations and their runtime composition are **not yet present** in the GateOne repository. Unit tests use test doubles and do not prove production key custody, approval issuance, replay durability, or SCAR persistence.

The GateOne Docker image currently serves only a static dashboard preview on loopback. It is not the Gate authorization API or Genesis service. Do not expose it publicly or treat its healthcheck as an authorization healthcheck.

Genesis remains **not security-approved** until the runtime trust providers are implemented, adversarial tests run against those real providers, and the outstanding G01–G06 audit findings are re-audited.

## Validation

- Genesis CI: [main-branch run](https://github.com/AppelJr/Genesis/actions/runs/42739267083)
- GateOne adapter tests: [GateOne Python Tests](https://github.com/AppelJr/gateone/actions/runs/42739761562)
- GateOne conformance: [GateOne Conformance Checks](https://github.com/AppelJr/gateone/actions/runs/42739761909)

These results validate code and test contracts only. They are not a production deployment, security certification, or legal opinion.
