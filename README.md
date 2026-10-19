# Genesis

Origin layer of the Sovereignty stack.

Genesis routes. It never invents authority.

Every TaskEnvelope, route request, and model invocation originates here as a Genesis event before GateOne weighs it and Sovereignty-AI-Gate executes it. Four-layer split: Genesis routes, Gate authorizes, DevAssist executes, Evidence records.

- Offline-first, provider-neutral
- Dedicated branches per AI (Claude, Grok/Ara, GPT/Codex, Copilot, DuckAI); PRs only, no direct push to main
- SCAR-hashed from commit zero
- Fail-closed: malformed envelopes rejected, never silently repaired

## Seed

- Seed string: `sovereignty-one:genesis:origin-layer:v0`
- Seed SHA-256: `65c7a6a6cdb394fa5a797ee03c007437d6a589511374ef59c40f75a1ccfe361e`
- Timestamp: 2026-10-19T19:14:00Z
