# Genesis → Sovereignty AI Gate Adapter Contract

Status: proposed integration contract; implementation lives in
\`Sovereignty-AI-Gate/devassist_contracts/genesis_adapter.py\`.

## Authority boundary

- Genesis creates and hashes TaskEnvelope data.
- Genesis approval fields are claims to validate, not authorization.
- Sovereignty AI Gate alone issues \`GateAuthorization\`.
- The adapter rejects missing, malformed, expired, mismatched, or tampered input.
- The adapter does not verify \`signature_b64\`; signature verification must be completed by the configured trust/identity verifier before this adapter is called.
- The adapter never executes tools or writes evidence.

## Field mapping

| Genesis field | Gate contract use |
|---|---|
| \`envelope_id\` | \`TaskEnvelope.task_id\` and Gate authorization task binding |
| \`actor\` | \`TaskEnvelope.requester\`; must equal constraints.actor_id |
| \`intent\` | \`TaskEnvelope.intent\` |
| \`constraints.scope\` | \`TaskEnvelope.scope\` |
| \`ts\` | \`TaskEnvelope.created_at\` |
| full Genesis envelope | SHA-256 payload digest in Gate TaskEnvelope |
| \`constraints.approval_id\` | Must match Gate-issued authorization ID; is not itself authority |
| \`constraints.expires_at\` | Must be timezone-aware ISO-8601; Gate authorization may not outlive it |
| \`constraints.policy_epoch\` | Type/range checked; active-epoch freshness must be checked by the Gate policy service |

Genesis \`target\` is retained in the signed/digested Genesis envelope but is not currently represented in the Gate TaskEnvelope schema. Do not infer a target binding from this adapter; a future contract revision must bind target explicitly before target-sensitive execution.

## Compatibility and limitations

- Genesis digest uses canonical JSON and unprefixed SHA-256 hex. Gate internal payload/contract digests use the \`sha256:\` prefix. The adapter verifies the Genesis digest in its original format, then computes a separate Gate payload digest.
- The adapter requires a Gate-issued authorization whose task ID and auth ID match the Genesis envelope.
- The adapter validates timestamp syntax and expiry, but does not establish the authenticity of a signature or the freshness of a policy epoch.
- Scope values are passed into the Gate contract, whose path checks reject absolute paths and parent traversal.
- GHOST mode rejects external routing. HYBRID external routing additionally requires owner approval and an allowlisted target.

## Validation

Run from the Gate repository root:

\`\`\`sh
python -m pytest -q tests/test_devassist_contracts.py tests/test_genesis_adapter.py
\`\`\`

Do not treat this adapter as production-approved until signature verification, policy-epoch freshness, target binding, and CI results are independently verified.
