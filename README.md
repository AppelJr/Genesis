# Genesis

Origin layer of the Sovereignty stack.

Genesis routes. It never invents authority.

Every TaskEnvelope, route request, and model invocation originates here as a Genesis event before GateOne weighs it and Sovereignty-AI-Gate executes it. Four-layer split: Genesis routes, Gate authorizes, DevAssist executes, Evidence records.

- Offline-first, provider-neutral
- Dedicated branches per AI (Claude, Grok/Ara, GPT/Codex, Copilot, DuckAI); PRs only, no direct push to main
- SCAR-hashed from commit zero
- Fail-closed: malformed envelopes rejected, never silently repaired

## Seed provenance (separated digests)

| Label | Algorithm | Value |
|---|---|---|
| Seed string | literal | `sovereignty-one:genesis:origin-layer:v0` |
| Seed digest | SHA-256 of seed string | `11f6ee3af76fd96e05b6ef3b786395e37c288c26f22f6bc7c4dfd4f693a5ad6a` |
| Genesis event hash | SHA-256 of `prev \|\| canon(full event body)` | `76522a846a3611d712ef4990b57cb2ec9baf238313f3fa07fe54305076077764` |
| Timestamp | ISO-8601 | `2026-10-19T19:14:00Z` |

Do not conflate seed digest with event hash. They are different values for different purposes.

## Authorization contract

`decide_route` requires ALL of:

- `approval_id` (non-empty string)
- `actor_id` (non-empty string)
- `policy_epoch` (non-negative int)
- `expires_at` (non-empty string)
- `scope` (non-empty list of strings)

Unknown constraint keys are rejected. Empty constraints are rejected. A field like `{"signed": true}` alone is **never** sufficient.

## SCAR integrity

`event_hash` covers `seq`, `ts`, `kind`, `actor`, `payload`, and `prev`. Metadata tampering is detectable by `verify()`.

## Status

Remediation against read-only audit G01–G06 in progress on `grok-branch`. Not security-approved until adversarial tests pass and gates are re-audited.


## SCAR device-signature evidence — 2026-12-29

**Correction: the owner-provided device event is signed and its Ed25519 signature was successfully verified. It must not be described as unsigned, awaiting signature, or signature-unverified.**

Evidence supplied from the owner's iSH terminal:

- Evidence reference: `device-scar-001` (event timestamp `2026-12-11T14:03:00Z`).
- Signature: SSHSIG / Ed25519, namespace `scar`; detached signature file `event.json.sig`.
- Verification: `ssh-keygen -Y verify` returned `Good "scar" signature for Derek` with key fingerprint `SHA256:SJnfIL40HIANkOq52twnHOpAkPMvfVTppFPN8hfDRq0` — **PASS**.
- Event-byte digest: SHA-256 `5f871b11155e1c0f3240766b58960213644a63e1cdd99490f0ab5a86c5af8f25`; `sha256sum -c` returned `event.json: OK` — **PASS**.
- Bundle integrity: `bundle.sha256` verification returned OK for `event.json`, `event.json.sig`, `allowed_signers`, and `verification.txt` — **PASS**.

These results establish the signature and the listed SHA-256 file-integrity checks for the supplied device evidence. They do **not** establish other properties:

| Property | Evidence status |
|---|---|
| Device event Ed25519 signature | **SIGNED / VERIFIED — PASS** |
| Event and bundle SHA-256 integrity checks | **PASS** |
| Provider token/billing measurement | **PENDING_MEASUREMENT** (event payload) |
| Persistent SCAR ledger append/read-back | **NOT_ESTABLISHED** |
| BLAKE3 event hash / chain finalization | **NOT_ESTABLISHED** |
| Merkle inclusion proof | **NOT_ESTABLISHED** |
| ML-DSA-87 signature on this SCAR event | **NOT_ESTABLISHED** |
| ML-DSA-87 + Ed25519 dual-signature on this SCAR event | **NOT_ESTABLISHED** |

Do not transfer the Ed25519 PASS to ledger persistence, BLAKE3, Merkle, ML-DSA-87, or ULPA accounting. Conversely, do not downgrade this verified Ed25519 signature to `UNSIGNED` because those separate controls remain open. GateOne task-authorization ML-DSA-87 evidence is a distinct artifact and is not proof of ML-DSA-87 signing of this SCAR event.

Provenance note: this status records the owner's supplied terminal transcript; it is not a claim that this repository independently re-ran verification or that the event has been appended to a repository ledger. Preserve the original event bytes and signature unchanged.
