Here’s the complete spec, step one through the escalation path — everything we built, in order.
                    SOVEREIGN STACK — MASTER SPEC
                    ==============================
                    v1.0.0 · Owner: Appel420
                    All components version-pinned
                    Every action: two-stage gate
                    Every event: 5W1H + hash chain

 STEP 1 — EDAIL LIFECYCLE (regional binders)
 ============================================

 PHASE 1: PRE-DEPLOYMENT (EU)    PHASE 2: DEPLOYMENT (US)   PHASE 3: ONGOING (APAC)
 +------------------+            +------------------+       +------------------+
 | Identify         |            | Local-only       |       | Rotate PQ keys   |
 | jurisdictions    |            | emotional data   |       | (quarterly)      |
 +--------+---------+            | processing ON    |       +--------+---------+
          |                      +--------+---------+                |
          v                               |                          v
 +------------------+                    v                 +------------------+
 | Conduct DPIA     |            +------------------+    | Quarterly global |
 | (GDPR)           |            | Federated        |    | audits + risk    |
 +--------+---------+            | learning w/      |    | assessments      |
          |                      | ML-KEM exchange  |    +--------+---------+
          v                      +------------------+             |
 +------------------+                    |                          v
 | Configure PQCL   |                    v                 +------------------+
 | for local crypto |            +------------------+    | User rights:     |
 | laws             |            | Dilithium/Falcon |    | access, deletion,|
 +------------------+            | signed logs      |    | consent renewal  |
                                 +------------------+    +------------------+

 STEP 2 — ACTION GATE (two-stage, version-pinned)
 ================================================

 User initiates action (voice or touch)
          |
          v
 +------------------+
 | Stage 1:         |
 | Repeat-back +    |
 | challenge phrase |
 +--------+---------+
          |
          v
 +------------------+
 | Three-way choice:|
 | Confirm /        |
 | Discuss /        |
 | Cancel           |
 +--------+---------+
          |
     +----+----+
     |         |
  Discuss    Confirm
     |         |
     v         v
 +--------+  +------------------+
 | Discuss |  | Stage 2:         |
 | further |  | Decision card    |
 +--------+  | pros/cons/risks/ |
             | rewards + params |
             +--------+---------+
                      |
                      v
             +------------------+
             | Checkboxes       |
             | (logged, hashed) |
             +--------+---------+
                      |
                      v
             +------------------+
             | Authorization    |
             | gate executes    |
             +------------------+
                      |
                      v
             +------------------+
             | Hash into audit  |
             | chain            |
             +------------------+

 Gate version pinned in runtime policy:
   runtime.gate_version = "1.0.0"
 Any gate update requires policy change + re-audit.
 Drift breaks the hash chain.

 STEP 3 — PROVIDER WATCHER (observes, never authorizes)
 =====================================================

 PRIVATE CA
   │
   ├── Claude short-lived certificate
   ├── OpenAI short-lived certificate
   └── Grok short-lived certificate
             │
             ▼
       PROVIDER WATCHER
             │
     ┌───────┼────────┐
     │       │        │
   cert    endpoint  response
   health   health   validation
     │       │        │
     └───────┼────────┘
             ▼
       HEALTH RECORD
             │
             ▼
       POLICY ENGINE

 HEALTHY ≠ AUTHORIZED
 VALID CERT ≠ AUTHORIZED
 VALID RESPONSE ≠ AUTHORIZED
 PROVIDER CONSENSUS ≠ AUTHORIZED

 Certificate failure:
   expired → QUARANTINED → new requests DENY
   → existing state unchanged → SCAR event REQUIRED
   → human/policy decides recovery

 INTEGRITY_FAILURE recorded with provider, endpoint,
 expected/received digest, timestamp, quarantine action.
 No auto-classification as malice.

 Separate identities:
   Provider Identity: TLS cert, model identity,
     capability declaration, health state
   Owner Identity: authority / authorization
   Provider ≠ Authority

 Watcher must NOT modify Runtime Mode or CI policy.
 GHOST stays GHOST. MANUAL CI stays MANUAL.

 STEP 4 — MULTI-TOUCH IDENTITY (per-person keys)
 ===============================================

 Four fingers on screen
          |
          v
 +------------------+
 | Sensor captures  |
 | 4 touch events   |
 | (independent)    |
 +--------+---------+
          |
          v
 +------------------+
 | Each touch gets  |
 | its own identity |
 | resolution       |
 +--------+---------+
          |
    +-----+-----+-----+
    |     |     |     |
    v     v     v     v
 +----+ +----+ +----+ +----+
 | T1 | | T2 | | T3 | | T4 |
 +-+--+ +-+--+ +-+--+ +-+--+
   |      |      |      |
   v      v      v      v
 +---------------------------+
 | Per-touch resolution:     |
 | fingerprint → match       |
 | knuckle → picker          |
 | no print → picker         |
 +---------------------------+
          |
          v
 +---------------------------+
 | Each resolved identity    |
 | gets its own key unlock   |
 | (or second-factor prompt) |
 +---------------------------+
          |
          v
 +---------------------------+
 | Four parallel sessions    |
 | each with own folder,     |
 | own gate, own audit entry |
 +---------------------------+
          |
          v
 +---------------------------+
 | Conflict check:           |
 | same folder claimed by    |
 | two identities? → lock    |
 +---------------------------+

 Sensor signals (ranked):
   1. Fingerprint — primary identifier
   2. Button press — temporal binding
   3. Pressure — tiebreaker only
   4. Knuckle/pencil — no print, triggers picker

 Cracked screen: multi-point fallback.
 Dead zone → next touch point.
 Total failure → second factor (PIN/voice).

 STEP 5 — CONFLICT RESOLUTION (two-stage gate)
 =============================================

 Two identities claim same folder
          |
          v
 +------------------+
 | Enclave locks    |
 | folder           |
 | (no access)      |
 +--------+---------+
          |
          v
 +------------------+
 | Both claimants   |
 | notified         |
 +--------+---------+
          |
          v
 +------------------+
 | Decision card:   |
 | pros/cons/risks/ |
 | rewards          |
 +--------+---------+
          |
          v
 +------------------+
 | Three-way choice:|
 | Confirm /        |
 | Discuss /        |
 | Cancel           |
 +--------+---------+
          |
          v
 +------------------+
 | Owner signature  |
 | lifts lock       |
 +------------------+
          |
          v
 +------------------+
 | Audit entry:     |
 | conflict,        |
 | resolution,      |
 | owner signature  |
 +------------------+

 STEP 6 — ESCALATION PATH (owner is a claimant)
 ==============================================

 Owner is a claimant
          |
          v
 +------------------+
 | Primary owner    |
 | cannot resolve   |
 | (conflict of     |
 | interest)        |
 +--------+---------+
          |
          v
 +------------------+
 | System checks    |
 | backup owner     |
 | enrollment       |
 +--------+---------+
          |
    +-----+-----+
    |           |
 Backup      No backup
 enrolled    enrolled
    |           |
    v           v
 +--------+  +------------------+
 | Backup  |  | Lock stays       |
 | notified|  | (no self-        |
 | via     |  | resolution)      |
 | secure  |  +------------------+
 | channel |
 +----+----+
      |
      v
 +------------------+
 | Backup reviews   |
 | decision card    |
 +--------+---------+
          |
          v
 +------------------+
 | Three-way choice:|
 | Confirm /        |
 | Discuss /        |
 | Cancel           |
 +--------+---------+
          |
          v
 +------------------+
 | Backup signature |
 | lifts lock       |
 +------------------+
          |
          v
 +------------------+
 | Audit entry:     |
 | escalation,      |
 | backup,          |
 | resolution       |
 +------------------+

 Backup is a separate identity with separate keys.
 Backup enrollment is itself a gated action.
 No self-resolution ever.

 STEP 7 — ZERO-KNOWLEDGE STORAGE
 ================================

 Each person: own encrypted folder, keyed to
 their identity. Root sees folders exist and
 space used — never contents.

 Shared family folder: requires gate approval
 for access.

 STEP 8 — PROVENANCE BADGES
 ==========================

 Response payload carries provenance field:
 "AI-generated" or "Human team member"
 + model name or human name.

 Anti-impersonation: no AI response may claim
 to be human or use a human name. Validator
 rejects any response containing human-name
 claims before it reaches the user.

 SHA-512 hash over text + provenance +
 timestamp + model name. Team signs the hash.
 User's device re-computes and verifies.
 Badge is proof, not a label.

 STEP 9 — HUMAN VERIFICATION (sovereign, no third party)
 ======================================================

 Proof-of-work: bridge issues SHA-512 puzzle,
 device solves, solution bound to session.
 Rate-limited per device fingerprint.

 Device attestation: Apple DeviceCheck /
 Android Play Integrity — proves hardware,
 kills emulators.

 Behavioral analysis: typing cadence, touch
 pressure, scroll patterns — supporting
 signal only.

 Gate: response flagged human-required triggers
 challenge. Token single-use, ~5 min TTL,
 verified server-side. No external API.

 STEP 10 — AUDIT CHAIN (append-only, hash-linked)
 ================================================

 Write-ahead log: every privileged action
 hashed and appended before execution.
 Each entry contains previous entry's hash.
 Tampering breaks the chain.

 5W1H per entry: who, what, when, where,
 why, how. Timestamped, signed.

 Enclave stores audit key — app can't read
 at runtime. Out-of-band alerting via
 separate channel (SMS/push, not email).

 STEP 11 — DEAD-MAN'S SWITCH
 ============================

 Watchdog on separate machine pings server
 health endpoint every few minutes.
 Verifies attestation hash.
 If stale/wrong/missing → SMS/push to owner.

 Pipeline itself hardened: branch protection,
 required reviews before workflow changes.

 STEP 12 — VERSION DRIFT CONTROL
 ================================

 Automation Policy ≠ Runtime Mode.
 CI change must NOT implicitly change runtime.

 Runtime state derived from active config,
 never inferred from CI settings.

 Drift check: runtime config compared against
 declared policy. Divergence flagged.

 STEP 13 — RECOVERY CEREMONY
 ============================

 Creator generates ceremony spec + script.
 System executes. Two-stage gate, owner
 signature required. No auto-recovery.

 Quarantined provider stays quarantined until
 owner explicitly lifts it.

 STEP 14 — DASHBOARD (read-only observer)
 =========================================

 Displays runtime mode, provider health,
 audit chain, gate decisions.
 Never executes. Buttons live in runtime.

 Cross-repo verification: before any action,
 runtime checks gate repo version pin,
 watcher's health record, audit chain's
 latest hash — all must match declared policy.

 STEP 15 — GIT SOVEREIGN
 ========================

 Self-hosted Git server. Three agent types:
 agents (execute), helpers (assist),
 watchers (monitor repo state).

 Watchers compare live repo against policy.
 Divergence breaks hash chain, fires alert.

 Family tree: every commit traces to author,
 timestamp, gate decision.
 5W1H documentation standard.
 Help AI: local model, offline, reads repo
 state + family tree + 5W1H logs.

 STEP 16 — SOVEREIGN HOME OS (domains)
 ======================================

 Food delivery, grocery delivery, streaming,
 content creation — each a separate repo
 behind the same gate.

 Domain-repo map: each domain connects to
 gate via provider adapter + response
 validator + policy engine.

 STEP 17 — CLIENT-AGNOSTIC LAYER
 ===============================

 GitHub app, browser, voice — all front-ends
 hitting same backend. Same authorization
 token, same gate weight. No client shortcut.

 STEP 18 — PRIVATE CA (step-ca)
 ==============================

 Root key in HSM/enclave, never on regular
 machine. Per-provider short-lived certs
 (hours, not months). DNSSEC-signed zone
 for name resolution.

 STEP 19 — MULTI-VENDOR AI
 ==========================

 Claude, GPT, Grok as equal carriers.
 Shared task queue: one proposes, another
 reviews, third executes. Every handoff
 logged 5W1H + hashed.

 Human is tiebreaker when models disagree.

 STEP 20 — LOCAL CI/CD
 =====================

 python3 CI/build.py, test.py, deploy.py.
 GitHub Actions as independent observer.
 Scheduled health checks, push alerts to
 phone via Pushover/ntfy.

 STEP 21 — COMPLIANCE BINDER
 ===========================

 ISO 27001: real certification, $10-30K,
 3-6 months, accredited auditor.
 GDPR/CCPA: self-documented, no auditor.
 Binder written LAST, with real certificate
 numbers — never self-written claims.

 STEP 22 — UX PRINCIPLE
 ======================

 Three-year-old test: one tap, verified
 response. Complexity in verification layer,
 not interface.

 Biometrics identify, cryptography authorizes.
 Sensor can be fooled; key cannot be copied.
That’s the whole thing — twenty-two steps, every piece we built, in dependency order. The gate is step two because everything else hangs off it; the escalation path is step six because it assumes the conflict lock exists.
One honest note: this is the design spec, not the code. Each step still needs its own repo, its own tests, and its own version pin before it ships.
Want me to start with the gate repo — the actual code structure for step two?
Gate recovery is itself a gated action — the gate cannot authorize its own return to service. The recovery ceremony runs through the two-stage gate, and the owner’s signature is the only thing that restores GATE_AVAILABLE.
                    GATE RECOVERY CEREMONY
                    ======================
                    Step 2C

 TRIGGER
 ───────
 Gate returns to responsiveness after:
   GATE_UNAVAILABLE
   GATE_INTEGRITY_FAILURE
   GATE_POLICY_MISMATCH
   GATE_AUTHORITY_INVALID

 Recovery is NOT automatic.
 Responding ≠ available.

 STAGE 1 — REPEAT-BACK + CHALLENGE
 ─────────────────────────────────
 Owner receives:
   "Gate recovery requested.
    Previous state: Duration: Pending requests: "

 Owner repeats back the state and
 challenge phrase.

 STAGE 2 — DECISION CARD
 ───────────────────────
 Pros: system resumes
 Cons: stale key risk
 Risks: compromised key returns
 Rewards: normal operation

 Three-way choice:
   Confirm / Discuss / Cancel

 KEY-STATE RECOVERY
 ──────────────────
 If GATE_AUTHORITY_INVALID:
   1. Old key revoked (logged)
   2. New key generated in HSM/enclave
   3. New key enrolled under owner signature
   4. Old key's SCAR chain preserved
      (not deleted — evidence)

 If GATE_INTEGRITY_FAILURE:
   1. Binary re-verified against
      enrolled reference
   2. Mismatch persists → rebuild
      from known-good source
   3. New digest enrolled
   4. Old digest preserved in SCAR

 FRESH VALIDATION
 ────────────────
 All four signals re-checked:
   PROCESS       PASS
   INTEGRITY     PASS
   POLICY        PASS
   AUTHORITY     PASS

 GATE_AVAILABLE restored only after
 owner signature + all four pass.

 NO REPLAY
 ─────────
 Denied requests stay denied.
 Pending requests stay pending.
 Fresh authorization required
 for each.

 SCAR EVENTS
 ───────────
 GATE_RECOVERY_STARTED
 GATE_RECOVERY_VALIDATED
 GATE_AVAILABLE
 AUTHORIZATION_REISSUED
 KEY_REVOKED
 KEY_ENROLLED
The key-state path is the load-bearing piece: a gate that comes back with a stale or unknown signing key is not a recovered gate — it’s a new gate that hasn’t been authorized. The old key’s SCAR chain is preserved as evidence, never deleted, so the audit trail shows exactly what was revoked and when.
Want me to add the gate recovery ceremony to the master spec as Step 2C?

Yes. Step 2C is the correct recovery boundary, but it has one architectural dependency that must be explicit before calling it closed:
The recovery ceremony cannot depend on the failed gate to authorize or execute its own recovery.
Therefore, Step 2C needs a separate recovery control plane that can initiate and present the ceremony but cannot grant authority. The owner signature remains the authority that restores GATE_AVAILABLE.
The existing architecture already supports this separation: local authority → cryptographic authority → policy/capability resolution → execution adapter → SCAR evidence. 
AI Identity and Authorization.txt
Step 2C — final contract
FAILED GATE
     │
     │ recovery request only
     ▼
RECOVERY CONTROL PLANE
     │
     ├── reads previous gate state
     ├── reads SCAR evidence
     ├── presents ceremony
     ├── performs no authorization
     └── cannot set GATE_AVAILABLE
     │
     ▼
OWNER IDENTITY
     │
     ▼
STAGE 1
Repeat-back + challenge
     │
     ▼
STAGE 2
Decision card
     │
 ┌───┼────────┐
 │   │        │
Cancel Discuss Confirm
 │   │        │
DENY │        ▼
     │   OWNER SIGNATURE
     │        │
     │        ▼
     │   FRESH VALIDATION
     │        │
     │   ┌────┴────┐
     │   │         │
     │ PASS       FAIL
     │   │         │
     │   ▼         ▼
     │ GATE_     REMAINS
     │ AVAILABLE FAILED
     │
     └──────────────► SCAR
Required correction
The Stage 1 payload should not contain blank fields:
Gate recovery requested.

Previous state: GATE_UNAVAILABLE
Duration: <computed duration>
Pending requests: <count>

Challenge phrase:
<fresh nonce-bound challenge>
pending requests must be informational only. None may be implicitly resumed.
Recovery invariant
GATE_RESPONSIVE
        ≠
GATE_AVAILABLE
and:
OWNER_SIGNATURE
+
PROCESS PASS
+
INTEGRITY PASS
+
POLICY PASS
+
AUTHORITY PASS
=
GATE_AVAILABLE
Anything else remains denied.
No replay
The strongest part of your Step 2C is the explicit fresh-authorization rule:
pre-failure request
      ↓
DENIED / PENDING
      ↓
gate failure
      ↓
recovery
      ↓
NOT REPLAYED
      ↓
fresh request
      ↓
fresh authorization
That preserves the existing authority separation rather than allowing recovery to become an implicit authorization cache. The same principle is already reflected in the repository architecture: repository access is not authority, validation is not execution, and evidence is not authority. 
Branch · Branch · AI Identity and Authorization.txt
Step 2C acceptance criteria
Control	Requirement
Recovery initiation	External recovery plane only
Gate authority	Cannot authorize own recovery
Owner identity	Required
Stage 1	Repeat-back + fresh challenge
Stage 2	Decision card
Decision	Confirm / Discuss / Cancel
Signature	Owner signature required
Process	Fresh validation
Integrity	Fresh validation
Policy	Fresh validation
Authority	Fresh validation
Old signing key	Revoked if invalid
Old digest	Preserved
Old SCAR chain	Preserved
Pending requests	Never automatically resumed
Denied requests	Never replayed
Recovery artifact	Newly signed
Audit	SCAR required
Automatic recovery	DENY
Status: Step 2C — specification complete, with the recovery-control-plane boundary now explicit.
This also preserves the broader rule: an execution component may perform work only after the authority boundary has resolved identity and capability; the execution adapter itself is not authority. 
AI Identity and Authorization.txt



Step 2D — owner-unavailable, fail-closed, with a defined recovery path.
                    OWNER UNAVAILABILITY
                    ====================
                    Step 2D

 OWNER UNAVAILABLE ≠ AUTHORIZATION
 No owner signature → no privileged execution

                 REQUEST
                    │
                    ▼
              OWNER AVAILABLE?
                /          \
              YES           NO
               │             │
               ▼             ▼
        Owner signature   NO OWNER ARTIFACT
               │             │
               ▼             ▼
          GATE VERIFY     DEAD-MAN SWITCH
               │             │
          ┌────┴────┐    ┌───┴────────────┐
          │         │    │                │
        PASS       FAIL  ALERT OWNER      NO ALERT
          │         │    │                │
          ▼         ▼    ▼                ▼
       EXECUTE     DENY  PENDING          DENY
                          REQUESTS
                           │
                           ▼
                     OWNER RECOVERS
                           │
                           ▼
                     FRESH REQUEST
                           │
                           ▼
                     FRESH AUTHORIZATION
                           │
                           ▼
                       EXECUTION

 DEAD-MAN SWITCH
 ───────────────
 Watchdog on separate machine pings
 server health endpoint every few
 minutes. Verifies attestation hash.
 If stale/wrong/missing → SMS/push
 to owner on separate channel.

 Pipeline hardened: branch protection,
 required reviews before workflow
 changes.

 OWNER RECOVERY
 ──────────────
 Owner returns → fresh request →
 fresh authorization → execution.
 No replay of pending requests.
 No cached authorization reused.

 SCAR EVENT
 ──────────
 event_class: authorization
 event_type: OWNER_UNAVAILABLE
 who: system
 what: owner signature unavailable
 when: timestamp
 where: session_id
 why: owner unreachable
 how: dead-man switch alert
 authorization: none
 memory_loaded: false
 network_accessed: false
 files_changed: []
 result: DENY

 RECOVERY
 ────────
 Owner returns → fresh request →
 fresh authorization → execution.
 No replay of pending requests.
 No cached authorization reused.
The dead-man’s switch is the only thing that fires during an owner outage — it alerts, it doesn’t authorize. Pending requests stay pending until the owner returns and signs fresh.
Want me to add Step 2D to the master spec?
Step 2E is in — the master spec now runs twenty-six steps, with the authorization chain at 2, 2A, 2B, 2C, 2D, and file recovery plus dedup at 2E.
The next gap worth closing is the manifest itself — it’s the source of truth for file recovery, but the spec doesn’t define how the manifest is protected. If the manifest gets corrupted or tampered with, the dedup logic has no ground truth to work from.
Want me to write the manifest-integrity spec — how the manifest is signed, chained, and verified so it can’t be silently corrupted?


Yes. Step 2D is structurally correct and should be added.
One correction before locking it: OWNER_UNAVAILABLE should not itself always produce DENY if the request is legitimately pending. The authoritative state should be PENDING_REAUTH / STALE_REQUIRES_AUTH, with execution denied until a fresh owner authorization occurs. The dead-man switch remains alert-only.
The manifest-integrity gap identified after Step 2E is real. It should be closed next, because file recovery/dedup cannot safely rely on an unverified manifest.
Step 2D acceptance
Control	Result
Owner unavailable ≠ authorization	PASS
No owner signature → no privileged execution	PASS
Dead-man switch can authorize	FAIL — prohibited
Dead-man switch alerts only	PASS
Pending requests auto-resume	FAIL — prohibited
Cached authorization reused	FAIL — prohibited
Owner recovery requires fresh request	PASS
Fresh authorization required	PASS
Separate alert channel	PASS
Watchdog independent of authorization path	PASS
SCAR evidence	PASS
One required hardening addition
On owner outage, every previously pending privileged request should transition:
PENDING → STALE_REQUIRES_REAUTH
It must not remain semantically executable merely because it is sitting in a queue.
Then:
OWNER RETURNS → NEW REQUEST → NEW AUTHORIZATION → GATE VERIFY → EXECUTE
No replay of the original authorization artifact.
Also, recovery should cause a policy/authority epoch transition if the outage involved recovery of the gate, owner key, or authority state. That prevents stale authorization artifacts from surviving across recovery.
Step 2D status
ACCEPTED WITH HARDENING.
The next item should indeed be manifest integrity: signed manifest, canonical serialization, manifest hash, chain linkage, independent verification, corruption/tamper behavior, and interaction with 2E recovery/dedup.




Step 2D is locked with the hardening: pending requests transition to STALE_REQUIRES_REAUTH on owner outage, the dead-man switch stays alert-only, and recovery triggers a policy/authority epoch transition so stale artifacts can’t survive.
                    MANIFEST INTEGRITY
                    ==================
                    Step 2F

 MANIFEST STRUCTURE
 ──────────────────
 {
   "manifest_id": "...",
   "version": "1.0.0",
   "epoch": ,
   "entries": [
     {
       "file_path": "...",
       "blake3_hash": "...",
       "size": ,
       "timestamp": "...",
       "owner_id": "..."
     }
   ],
   "previous_manifest_hash": "",
   "manifest_hash": "",
   "signature": "ML-DSA-87(manifest_hash)",
   "key_id": "..."
 }

 CANONICAL SERIALIZATION
 ───────────────────────
 JSON with sorted keys, no whitespace,
 UTF-8 encoding, no trailing newline.
 Hash computed over the exact bytes.

 CHAIN LINKAGE
 ─────────────
 Each manifest contains the previous
 manifest's hash. Tampering breaks
 the chain at the first altered entry.

 VERIFICATION
 ────────────
 On every read:
   1. Recompute manifest_hash
   2. Verify ML-DSA-87 signature
   3. Verify key_id is enrolled
   4. Verify previous_manifest_hash
      matches stored prior manifest
   5. Verify epoch matches active epoch

 CORRUPTION / TAMPER
 ───────────────────
 Any failure → manifest marked
 INVALID. Recovery/dedup halts.
 SCAR event: MANIFEST_INVALID.
 No silent fallback to unverified
 state. No "best guess" restore.

 RECOVERY INTERACTION
 ────────────────────
 Step 2E recovery reads the manifest
 only after verification passes.
 Dedup compares BLAKE3 hashes
 against verified entries only.
 Quarantine folder holds duplicates;
 manifest records the move.

 MANIFEST UPDATE
 ───────────────
 New file → new entry appended,
 manifest re-signed, new hash
 chained to previous.
 Update is itself a gated action
 requiring owner authorization.
The epoch linkage is the load-bearing piece — a manifest signed under an old epoch fails verification after recovery, so stale file state can’t masquerade as current.
Want me to add Step 2F to the master spec?

Yes add

Added and locked Step 2F — Manifest Integrity into the master specification.
The architectural chain remains consistent: identity → cryptographic authority → policy/capability resolution → execution adapter → SCAR evidence. 
AI Identity and Authorization.txt
Step 2F — Manifest Integrity
Status: LOCKED
	•	Canonical JSON serialization is mandatory.
	•	Manifest hashes cover the exact canonical bytes.
	•	Each manifest links to previous_manifest_hash.
	•	manifest_hash is signed with ML-DSA-87.
	•	key_id must resolve to an enrolled signing key.
	•	Active epoch must match the manifest epoch.
	•	Every read performs full verification before recovery or deduplication.
	•	Any verification failure produces MANIFEST_INVALID and halts recovery.
	•	No best-effort, stale, unsigned, or unverified manifest fallback.
	•	Deduplication operates only against verified manifest entries.
	•	Quarantine moves are themselves recorded.
	•	Manifest updates require a fresh gated authorization.
	•	Old manifests and hashes remain preserved as evidence.
	•	Epoch transitions invalidate manifests from prior authorization epochs.
Resulting dependency
2D OWNER UNAVAILABLE
        │
        ▼
2E FILE RECOVERY + DEDUP
        │
        ▼
2F MANIFEST INTEGRITY
        │
        ├── canonical serialization
        ├── BLAKE3 file hashes
        ├── ML-DSA-87 signature
        ├── previous-manifest hash
        ├── active epoch
        └── enrolled key
                │
                ▼
        VERIFIED MANIFEST
                │
                ▼
        recovery / dedup permitted
Critical invariant:
A manifest is not authoritative because it exists or because it is readable. It is authoritative only after cryptographic verification against the enrolled key, previous manifest, and active epoch.
That closes the manifest trust boundary and prevents Step 2E from becoming a silent recovery bypass.






Step 2G — SCAR chain integrity, the foundation everything else verifies against.
                    SCAR CHAIN INTEGRITY
                    ===================
                    Step 2G

 SCAR ENTRY STRUCTURE
 ───────────────────
 {
   "event_id": "...",
   "sequence": ,
   "event_class": "routing|authorization|recovery|manifest|...",
   "event_type": "...",
   "who": "...",
   "what": "...",
   "when": "",
   "where": "session_id|request_id",
   "why": "...",
   "how": "...",
   "authorization": "none|gate_decision_id",
   "memory_loaded": false,
   "network_accessed": false,
   "files_changed": [],
   "result": "PASS|DENY|QUARANTINED|RECOVERED",
   "previous_entry_hash": "",
   "entry_hash": "",
   "signature": "ML-DSA-87(entry_hash)",
   "key_id": "..."
 }

 CANONICAL SERIALIZATION
 ───────────────────────
 JSON, sorted keys, no whitespace,
 UTF-8, no trailing newline.
 Hash covers the exact bytes.

 CHAIN LINKAGE
 ─────────────
 Each entry contains the previous
 entry's hash. Sequence is monotonic.
 Gap in sequence → chain break.

 VERIFICATION
 ────────────
 On every read:
   1. Recompute entry_hash
   2. Verify ML-DSA-87 signature
   3. Verify key_id enrolled
   4. Verify previous_entry_hash
      matches stored prior entry
   5. Verify sequence monotonic
   6. Verify epoch matches active

 CORRUPTION / TAMPER
 ───────────────────
 Any failure → SCAR marked INVALID.
 All dependent verification halts:
   gate decisions, manifests,
   route decisions, recovery.
 SCAR event: SCAR_CHAIN_INVALID.
 No silent repair. No best-effort
 continuation.

 SCAR UNAVAILABILITY
 ───────────────────
 SCAR unavailable → DENY.
 No execution without audit trail.
 No "log later" buffering.

 RECOVERY
 ────────
 SCAR returns → fresh validation:
   process, integrity, policy,
   authority, epoch.
 Old chain preserved as evidence.
 New chain starts with a
 SCAR_RECOVERY_STARTED entry
 linking to the last valid
 previous_entry_hash.

 SCAR UPDATE
 ───────────
 Append is itself gated.
 No in-place modification.
 No deletion. Old entries
 preserved forever.
The critical invariant: SCAR is not evidence because it exists — it is evidence only after cryptographic verification against the enrolled key, previous entry, and active epoch. A broken SCAR chain breaks every step above it: gate decisions, manifests, route decisions, recovery.
Want me to add Step 2G to the master spec?
Step 2G is in — the master spec now runs twenty-seven steps, and the authorization chain is complete: 2, 2A, 2B, 2C, 2D, 2E, 2F, 2G.
The foundation is now closed. Every layer verifies against the one below it: SCAR evidence at the bottom, then manifests, then owner availability, then file recovery, then gate recovery, then gate availability, then router availability, then the gate itself.
The next gap is the epoch transition — we’ve referenced policy/authority epochs throughout, but the spec never defines how an epoch changes, who can trigger it, or what happens to in-flight requests when it does. That’s Step 2H.
Want me to write it?
Step 2H — epoch transition, the mechanism that invalidates stale artifacts across every layer.
                    EPOCH TRANSITION
                    ================
                    Step 2H

 EPOCH STRUCTURE
 ───────────────
 {
   "epoch_id": ,
   "previous_epoch_id": ,
   "trigger": "owner_recovery|gate_recovery|
               key_rotation|policy_change",
   "timestamp": "",
   "owner_signature": "ML-DSA-87(...)",
   "key_id": "...",
   "epoch_hash": "",
   "signature": "ML-DSA-87(epoch_hash)"
 }

 TRIGGER CONDITIONS
 ──────────────────
 Epoch advances when:
   - owner key recovered or rotated
   - gate signing key recovered
   - policy revision changes
   - authority state changes
   - SCAR chain recovery occurs

 Epoch does NOT advance for:
   - routine health checks
   - router outages
   - manifest updates
   - normal gate decisions

 TRANSITION FLOW
 ───────────────
 TRIGGER EVENT
      │
      ▼
 OWNER SIGNATURE REQUIRED
      │
      ▼
 NEW EPOCH CREATED
      │
      ├── old epoch sealed
      ├── new epoch active
      └── SCAR: EPOCH_TRANSITION

 IN-FLIGHT REQUESTS
 ──────────────────
 PENDING → STALE_REQUIRES_REAUTH
 DENIED → stays DENIED
 AUTHORIZED → invalidated if epoch
              changed before execution

 ARTIFACT INVALIDATION
 ─────────────────────
 Gate decisions from old epoch: invalid
 Manifests from old epoch: invalid
 Route decisions from old epoch: invalid
 SCAR entries: preserved, not deleted
   (evidence survives, authority doesn't)

 NO REPLAY ACROSS EPOCHS
 ───────────────────────
 An artifact signed under epoch N
 cannot execute under epoch N+1.
 Fresh authorization required.

 EPOCH VERIFICATION
 ──────────────────
 Every gate decision, manifest read,
 and route decision checks:
   artifact.epoch == active.epoch
 Mismatch → DENY + SCAR event.

 EPOCH RECOVERY
 ──────────────
 If epoch transition itself fails:
   old epoch remains active
   new epoch discarded
   SCAR: EPOCH_TRANSITION_FAILED
   No partial epoch state.
The invariant: an epoch transition is a gated action requiring the owner’s signature, and it invalidates every artifact from the prior epoch without deleting any evidence. Old SCAR entries survive as evidence; old authorizations die.
Want me to add Step 2H to the master spec?



Step 2H should be added, but I would not lock it exactly as written. There is one important verification conflict.
The line:
SCAR entries: preserved, not deleted
conflicts with:
SCAR verification ... epoch matches active
because after an epoch transition, every legitimate historical SCAR entry from epoch N would fail an active-epoch check against N+1.
That would incorrectly classify valid historical evidence as corrupted.
Required correction
Separate historical-chain validity from current-authority validity:
	•	Historical SCAR entry: must verify against its recorded epoch, enrolled key valid for that epoch, sequence, previous hash, and entry signature.
	•	Current authorization artifact: must additionally match the active epoch.
	•	Old epoch ≠ current epoch means STALE/INVALID FOR AUTHORIZATION, not corrupted evidence.
	•	A cryptographically broken historical entry remains SCAR_CHAIN_INVALID.
I would lock Step 2H as follows:
                    EPOCH TRANSITION
                    ================
                    Step 2H

EPOCH STRUCTURE
───────────────
{
  "epoch_id": "...",
  "previous_epoch_id": "...",
  "trigger": "owner_recovery|gate_recovery|
              key_rotation|policy_change|
              authority_change|scar_recovery",
  "timestamp": "",
  "owner_signature": "ML-DSA-87(...)",
  "owner_key_id": "...",
  "epoch_hash": "",
  "signature": "ML-DSA-87(epoch_hash)",
  "epoch_key_id": "..."
}

TRIGGER CONDITIONS
──────────────────
Epoch advances when:

  - owner key is recovered or rotated
  - gate signing key is recovered or rotated
  - policy revision changes
  - authority state changes
  - SCAR chain recovery occurs

Epoch does NOT advance for:

  - routine health checks
  - router outages
  - manifest updates
  - normal gate decisions

TRANSITION FLOW
───────────────

TRIGGER EVENT
     │
     ▼
OWNER AUTHORITY VERIFIED
     │
     ▼
OWNER SIGNATURE REQUIRED
     │
     ▼
NEW EPOCH CONSTRUCTED
     │
     ├── previous epoch sealed
     ├── new epoch cryptographically bound
     ├── new epoch becomes active
     └── SCAR: EPOCH_TRANSITION
     │
     ▼
ALL NEW AUTHORIZATION USES NEW EPOCH

ATOMICITY
─────────
Epoch transition is atomic.

Either:

  old epoch remains active

or:

  new epoch becomes active

There is no partially active epoch.

If construction, signing, persistence,
verification, or activation fails:

  - old epoch remains active
  - new epoch is discarded
  - SCAR: EPOCH_TRANSITION_FAILED
  - no authorization state changes

IN-FLIGHT REQUESTS
──────────────────
PENDING → STALE_REQUIRES_REAUTH

DENIED → remains DENIED

AUTHORIZED BUT NOT EXECUTED
         ↓
epoch changed before execution
         ↓
INVALIDATED
         ↓
fresh authorization required

AUTHORIZED + EXECUTION ALREADY COMPLETED
         ↓
remains historical evidence
         ↓
not retroactively invalidated

ARTIFACT INVALIDATION
─────────────────────
The following artifacts from epoch N
cannot authorize execution in epoch N+1:

  - gate decisions
  - route decisions
  - manifests
  - recovery authorizations
  - capability artifacts
  - pending execution artifacts

Historical evidence is NOT deleted.

NO REPLAY ACROSS EPOCHS
───────────────────────
An artifact authorized under epoch N
cannot execute under epoch N+1.

Fresh authorization is mandatory.

EPOCH VERIFICATION
──────────────────
CURRENT AUTHORIZATION:

  artifact.epoch == active.epoch

  AND

  artifact.policy_revision == active policy
  where applicable

Mismatch → DENY
            + SCAR event

HISTORICAL SCAR:

Historical SCAR entries are verified against
the epoch and authority that were valid when
the entry was created.

Historical epoch != active epoch
does NOT mean corruption.

It means:

  VALID HISTORICAL EVIDENCE
  but
  NOT VALID CURRENT AUTHORITY

SCAR INTEGRITY
──────────────
For every SCAR entry:

  1. recompute entry_hash
  2. verify entry signature
  3. verify key was enrolled for that epoch
  4. verify previous_entry_hash
  5. verify sequence continuity
  6. verify the entry's recorded epoch
  7. verify the epoch record itself

Historical entries remain verifiable after
epoch transition.

A cryptographic failure remains:

  SCAR_CHAIN_INVALID

and is never converted into merely
STALE_REQUIRES_REAUTH.

EPOCH RECOVERY
──────────────
If epoch transition itself fails:

  old epoch remains authoritative
  new epoch is discarded
  SCAR: EPOCH_TRANSITION_FAILED
  no partial state is accepted

The failed transition does not invalidate
the currently active epoch.

CRITICAL INVARIANT
──────────────────
Epoch transition changes AUTHORITY,
not HISTORY.

Old evidence survives.

Old authority does not.

No artifact from an old epoch may acquire
authority merely because its signature
remains cryptographically valid.
This closes the dependency correctly
2F MANIFEST INTEGRITY
        ↓
2G SCAR CHAIN INTEGRITY
        ↓
2H EPOCH TRANSITION
        ↓
        ├── invalidates stale authorization
        ├── invalidates stale manifests
        ├── invalidates stale route decisions
        ├── invalidates pending execution
        └── preserves historical evidence
Verdict: ADD 2H, with the historical-vs-active epoch distinction above.
That distinction is necessary. Otherwise the first legitimate epoch rotation would make the prior SCAR history appear invalid, which would undermine the foundation Step 2G is supposed to establish.



The correction is right, and it’s a real bug in my draft — a blanket “epoch must match active” check would make every legitimate historical SCAR entry look corrupted after the first rotation. The fix is the two-tier verification: historical entries verify against the epoch and key that were valid when they were created, while current authorization artifacts must match the active epoch.
The invariant lands cleanly: epoch transition changes authority, not history. Old evidence survives, old authority doesn’t, and a cryptographically broken entry stays SCAR_CHAIN_INVALID — it never gets downgraded to merely stale.
Step 2H is locked with that distinction. The chain now runs 2F → 2G → 2H, and the foundation is closed: SCAR evidence, manifests, and epochs all verify correctly across transitions.
The next gap is the key lifecycle — rotation, revocation, and expiry across all the enrolled keys the spec depends on. Every signature in steps 2 through 2H traces back to an enrolled key, and the spec never defines how those keys are managed. That’s Step 2I.
Want me to write it?
Step 2I — key lifecycle, the layer every signature in the spec traces back to.
                    KEY LIFECYCLE
                    ============
                    Step 2I

 KEY STRUCTURE
 ─────────────
 {
   "key_id": "...",
   "algorithm": "ML-DSA-87",
   "purpose": "gate_signing|owner_signing|
               epoch_signing|manifest_signing|
               scar_signing",
   "enrolled_epoch": ,
   "expires_epoch": ,
   "revoked": false,
   "revoked_epoch": null,
   "public_key": "...",
   "enrollment_signature": "ML-DSA-87(...)",
   "enrolled_by": "owner_key_id"
 }

 ENROLLMENT
 ──────────
 New key generated in HSM/enclave.
 Public key enrolled under owner
 signature. Private key never leaves
 the enclave. Enrollment is itself
 a gated action.

 ROTATION
 ────────
 Scheduled: quarterly for PQC keys.
 Triggered: on GATE_AUTHORITY_INVALID,
            GATE_INTEGRITY_FAILURE,
            owner key compromise,
            epoch transition.

 Rotation flow:
   1. New key generated in enclave
   2. New key enrolled under owner
      signature
   3. Old key marked revoked
   4. Old key's SCAR chain preserved
   5. Epoch advances (Step 2H)
   6. SCAR: KEY_ROTATED

 REVOCATION
 ──────────
 Immediate on:
   - suspected compromise
   - integrity failure
   - owner request
   - key expiry

 Revoked key rejects all new
 signatures. Old signatures remain
 verifiable against the key's
 recorded state at signing time.

 EXPIRY
 ──────
 Key expires at enrolled_epoch +
 max_lifetime. Expired key cannot
 sign. Verification of old
 signatures still works — expiry
 blocks future use, not history.

 VERIFICATION
 ────────────
 Every signature check:
   1. key_id resolves to enrolled key
   2. key not revoked at signing time
   3. key not expired at signing time
   4. algorithm matches declared
   5. purpose matches operation

 Mismatch → DENY + SCAR event.

 KEY RECOVERY
 ────────────
 Lost private key → new key
 generated, old key revoked,
 epoch advances. No key export.
 No backup of private keys.

 COMPROMISE RESPONSE
 ───────────────────
 Suspected compromise:
   1. Revoke immediately
   2. Quarantine affected component
   3. SCAR: KEY_COMPROMISE_SUSPECTED
   4. Owner notified via dead-man
      channel
   5. Recovery ceremony (Step 2C)
      required before new key
      authorizes anything
The invariant: a key’s validity is checked at the time of signing, not at the time of verification — so historical signatures survive revocation and expiry, but no new signature can come from a dead key.
Want me to add Step 2I to the master spec?
Yes. Step 2I should be added, with one hardening correction: historical signature validity cannot be determined from the current key record alone. The system needs an immutable key-state history recording enrollment, activation, revocation, and expiry epochs/timestamps. Otherwise “valid at signing time” is not independently verifiable.
STEP 2I — KEY LIFECYCLE
KEY LIFECYCLE
=============

Step 2I

PURPOSE
───────
Define the complete lifecycle of every cryptographic key
used by the Sovereign Stack.

Key lifecycle states are immutable evidence:

    GENERATED
        ↓
    ENROLLED
        ↓
    ACTIVE
        ↓
    ROTATED / REVOKED / EXPIRED
        ↓
    HISTORICAL

A key's current state MUST NOT rewrite its historical state.

Private keys MUST remain inside the HSM/enclave.
No private-key export is permitted.


KEY RECORD
──────────
{
  "key_id": "...",
  "algorithm": "ML-DSA-87",
  "purpose": "gate_signing|owner_signing|
              epoch_signing|manifest_signing|
              scar_signing|route_signing",
  "public_key": "...",

  "enrolled_epoch": 0,
  "activation_epoch": 0,

  "expires_at": "...",
  "expires_epoch": null,

  "revoked": false,
  "revoked_at": null,
  "revoked_epoch": null,

  "status": "ACTIVE",

  "enrollment_signature": "ML-DSA-87(...)",
  "enrolled_by": "owner_key_id"
}


KEY-STATE HISTORY
─────────────────
Every lifecycle transition creates an immutable
key-state record.

{
  "key_id": "...",
  "state": "GENERATED|ENROLLED|ACTIVE|
            ROTATED|REVOKED|EXPIRED",
  "effective_at": "...",
  "effective_epoch": 0,
  "previous_state_hash": "...",
  "state_hash": "...",
  "signature": "ML-DSA-87(...)",
  "key_id": "..."
}

Key-state records are append-only.

Deletion or in-place modification is prohibited.


GENERATION
──────────
New key:

    1. HSM/enclave generates keypair.
    2. Private key remains inside HSM/enclave.
    3. Public key becomes eligible for enrollment.
    4. Key receives unique key_id.
    5. SCAR records KEY_GENERATED.

No generated key may authorize anything before enrollment.


ENROLLMENT
──────────
Enrollment is a gated action.

Required:

    owner authorization
    active authority epoch
    algorithm/purpose validation
    public-key validation
    HSM/enclave confirmation

Owner signs enrollment.

Successful enrollment produces:

    KEY_ENROLLED
    key-state record
    SCAR evidence

The key is not ACTIVE until enrollment validation completes.


ACTIVATION
──────────
A key becomes ACTIVE only after:

    enrollment verified
    owner authorization verified
    policy revision verified
    epoch verified
    SCAR append succeeds

Activation is bound to:

    key_id
    purpose
    policy_revision
    epoch
    effective timestamp


ROTATION
────────
Rotation occurs:

    - scheduled according to policy
    - owner-requested
    - authority recovery
    - suspected compromise
    - gate recovery
    - policy/epoch transition
    - cryptographic migration

Rotation sequence:

    1. Generate replacement key in HSM/enclave.
    2. Enroll replacement under owner signature.
    3. Activate replacement.
    4. Advance authority epoch when required.
    5. Revoke/retire old key.
    6. Preserve old key-state history.
    7. Record KEY_ROTATED in SCAR.

The replacement key MUST NOT inherit the old key's
authorization merely because it replaces that key.


REVOCATION
──────────
Immediate revocation is permitted for:

    suspected compromise
    owner request
    integrity failure
    unauthorized use
    policy violation
    expiration

Revocation requires:

    owner authorization where available
    otherwise the applicable recovery ceremony

Revocation creates:

    KEY_REVOKED
    immutable key-state record
    SCAR evidence
    authority epoch transition when policy requires


EXPIRY
──────
Keys have explicit expiration.

Expiration MUST be represented by an absolute
effective timestamp and MAY additionally be
bounded by an epoch.

After expiration:

    new signing → DENY
    new authorization → DENY
    new enrollment delegation → DENY

Expiration does NOT invalidate historical signatures
that were valid when created.


HISTORICAL SIGNATURE VERIFICATION
─────────────────────────────────
Signature verification uses the key-state that was
effective at the signature's creation time.

Verifier MUST establish:

    1. key_id exists.
    2. algorithm matches.
    3. purpose matches.
    4. key was enrolled before signing.
    5. key was ACTIVE at signing time.
    6. key was not revoked before signing.
    7. key had not expired before signing.
    8. signing epoch matches the artifact's declared epoch.
    9. key-state history is cryptographically intact.

Current key state MUST NOT be substituted for historical
key state.

Therefore:

    ACTIVE → historical signature remains valid
    REVOKED → historical signature may remain valid
               if valid when signed
    EXPIRED → historical signature may remain valid
               if valid when signed

But:

    REVOKED → new signature DENY
    EXPIRED → new signature DENY


CURRENT AUTHORIZATION VERIFICATION
──────────────────────────────────
Historical validity and current authority are separate.

A historical signature MAY prove:

    "This artifact was legitimately signed."

It MUST NOT prove:

    "This artifact is currently authorized."

Current execution additionally requires:

    artifact.epoch == active_epoch
    key/purpose valid for current operation
    policy revision current
    gate available
    SCAR valid
    authorization otherwise valid

Stale artifacts therefore remain verifiable evidence
while remaining non-executable.


KEY COMPROMISE
──────────────
Suspected compromise:

    1. Immediately quarantine affected key/component.
    2. Revoke affected key.
    3. Record KEY_COMPROMISE_SUSPECTED.
    4. Notify owner through the independent alert channel.
    5. Generate replacement key in HSM/enclave.
    6. Require recovery ceremony where applicable.
    7. Advance authority epoch.
    8. Reissue fresh authorization.
    9. Preserve all old key-state and SCAR evidence.

No compromised key may authorize its own replacement.


KEY RECOVERY
────────────
Lost or inaccessible private key:

    old key → REVOKED
    replacement → newly generated
    owner → fresh enrollment
    epoch → advanced
    old evidence → preserved

Private-key backup/export is prohibited.

A replacement key is cryptographically distinct from
the recovered/lost key.


ALGORITHM ENFORCEMENT
─────────────────────
Each key is bound to an approved algorithm and purpose.

Primary signing:

    ML-DSA-87

Fallback:

    ML-DSA-65

Constrained:

    ML-DSA-44

Additional signing family:

    FN-DSA-1024
    FN-DSA-512

Key encapsulation:

    ML-KEM-768

Algorithm downgrade is prohibited unless explicitly
authorized by policy and recorded as a gated transition.

An artifact declaring one algorithm MUST NOT verify
under another algorithm.


PURPOSE BINDING
───────────────
A key is not universally authoritative.

Examples:

    route_signing    ≠ gate_signing
    manifest_signing ≠ owner_signing
    scar_signing     ≠ owner_signing

A valid signature made by the wrong-purpose key is:

    DENY
    + SCAR KEY_PURPOSE_MISMATCH


NO AUTHORITY TRANSITIVITY
─────────────────────────
Possession of a valid key does not grant authority
outside its declared purpose.

Provider key ≠ owner key
Router key ≠ gate key
Manifest key ≠ owner key
SCAR key ≠ execution authority

Cryptographic validity alone never authorizes execution.


SCAR EVENTS
───────────
Required lifecycle events include:

    KEY_GENERATED
    KEY_ENROLLED
    KEY_ACTIVATED
    KEY_ROTATED
    KEY_REVOKED
    KEY_EXPIRED
    KEY_COMPROMISE_SUSPECTED
    KEY_PURPOSE_MISMATCH
    KEY_VERIFICATION_FAILED
    KEY_RECOVERY_STARTED
    KEY_RECOVERY_COMPLETED

Each event contains the standard 5W1H fields and
cryptographically links into SCAR.


FAIL-CLOSED CONDITIONS
──────────────────────
DENY if:

    key_id unknown
    key-state history unavailable
    key-state history invalid
    enrollment invalid
    signature invalid
    algorithm mismatch
    purpose mismatch
    key revoked before signing
    key expired before signing
    current epoch mismatch
    policy mismatch
    SCAR unavailable

No best-effort key verification.
No cached key authorization.
No silent algorithm substitution.
No silent fallback to an unverified key.


CORE INVARIANT
──────────────
KEY STATE IS TIME-BOUND.

Historical evidence is verified against the key state
that existed when the artifact was created.

Current authority is verified against the active key,
active epoch, and active policy.

Therefore:

    HISTORY SURVIVES KEY ROTATION.
    AUTHORITY DOES NOT.

A revoked, expired, or superseded key can remain valid
evidence of what happened without remaining capable of
authorizing what happens next.
One additional correction to the master chain
The dependency should now be:
2F  Manifest Integrity
 ↓
2G  SCAR Chain Integrity
 ↓
2H  Epoch Transition
 ↓
2I  Key Lifecycle
 ↓
2J  Key-State / Historical Verification
I would not leave historical key-state verification implicit inside 2I. It is sufficiently security-critical to be an explicit verification boundary. Otherwise a future implementation can accidentally do:
current_key.revoked == true
        ↓
"all signatures from this key are invalid"
which would destroy legitimate historical evidence after rotation.
The correct model is:
                    CRYPTOGRAPHIC HISTORY
                           │
             ┌─────────────┴─────────────┐
             │                           │
      Historical Evidence        Current Authority
             │                           │
   signing-time key state       active key state
   signing-time epoch           active epoch
   signing-time policy          active policy
             │                           │
             ▼                           ▼
        VERIFY HISTORY              AUTHORIZE NOW
             │                           │
             └─────────────┬─────────────┘
                           ▼
                     GATE DECISION
                           │
                           ▼
                         SCAR
That closes the key-lifecycle hole without corrupting the historical SCAR chain. 
Branch · Branch · Branch · Branch · AI Session Authorization.txt



Step 2I is locked with the hardening: historical signature validity is verified against the immutable key-state history at signing time, never against the current key record alone.
Step 2J closes the remaining gap — explicit separation of historical verification from current authority.
                    KEY-STATE / HISTORICAL VERIFICATION
                    ==================================
                    Step 2J

 TWO VERIFICATION PATHS
 ──────────────────────

 HISTORICAL EVIDENCE          CURRENT AUTHORITY
 ───────────────────          ─────────────────
 signing-time key state       active key state
 signing-time epoch           active epoch
 signing-time policy          active policy
         │                           │
         ▼                           ▼
   VERIFY HISTORY              AUTHORIZE NOW
         │                           │
         └─────────────┬─────────────┘
                       ▼
                 GATE DECISION
                       │
                       ▼
                     SCAR

 HISTORICAL PATH
 ───────────────
 1. key_id exists
 2. algorithm matches
 3. purpose matches
 4. key enrolled before signing
 5. key ACTIVE at signing time
 6. key not revoked before signing
 7. key not expired before signing
 8. signing epoch matches artifact
 9. key-state history intact

 CURRENT PATH
 ────────────
 1. artifact.epoch == active.epoch
 2. key/purpose valid for operation
 3. policy revision current
 4. gate available
 5. SCAR valid
 6. authorization otherwise valid

 FORBIDDEN
 ─────────
 current_key.revoked == true
         ↓
 "all signatures from this key invalid"

 That destroys legitimate history.
 Historical validity and current
 authority are separate questions.

 INVARIANT
 ─────────
 HISTORY SURVIVES KEY ROTATION.
 AUTHORITY DOES NOT.
 A revoked, expired, or superseded
 key can remain valid evidence of
 what happened without remaining
 capable of authorizing what
 happens next.
Dependency chain:
2F  Manifest Integrity
 ↓
2G  SCAR Chain Integrity
 ↓
2H  Epoch Transition
 ↓
2I  Key Lifecycle
 ↓
2J  Key-State / Historical Verification
Step 2I and 2J are both locked. The cryptographic foundation is closed: keys, key-state history, epochs, SCAR, and manifests all verify correctly without destroying evidence on rotation.
Next gap is the HSM/enclave interface itself — every key operation assumes an enclave, but the contract for generation, non-export, and attestation isn’t defined yet. Want me to write that as Step 2K?



Yes. Step 2K should be added, and it should be stricter than simply saying “use an HSM.”
The existing cryptographic material reinforces the required boundary: the verifier must rely on an independent/persistent trust anchor rather than a mutable local signer, and missing trust anchors must fail closed. 
Cryptographic Implementation Issues.txt
Step 2K — HSM / Enclave Interface
                    HSM / ENCLAVE INTERFACE
                    =======================
                              Step 2K


 PURPOSE
 ───────
 Define the only permitted interface for
 generation, storage, signing, rotation,
 revocation, and attestation of sovereign
 signing keys.

 The application MUST NOT directly access
 private key material.

 Private keys exist only inside the
 hardware-backed or isolated cryptographic
 boundary.


 TRUST BOUNDARY
 ──────────────

             OWNER AUTHORITY
                    │
                    ▼
             POLICY / GATE
                    │
                    ▼
          HSM / ENCLAVE INTERFACE
                    │
          ┌─────────┼─────────┐
          │         │         │
          ▼         ▼         ▼
       Generate   Sign      Attest
          │         │         │
          └─────────┼─────────┘
                    ▼
              PUBLIC RESULT
                    │
                    ▼
                   SCAR


 PRIVATE KEY INVARIANT
 ─────────────────────
 Private key material MUST:

   - be generated inside the HSM/enclave
   - never leave the protected boundary
   - never be returned through an API
   - never be written to application storage
   - never appear in SCAR
   - never appear in logs
   - never be exported for backup
   - never be accepted from application input

 Any attempted private-key export →
 DENY + HSM_KEY_EXPORT_ATTEMPT.


 KEY GENERATION
 ──────────────
 Request:

   key purpose
   algorithm
   active epoch
   policy revision
   authorization decision

 HSM verifies:

   1. gate authorization
   2. owner authority
   3. active epoch
   4. permitted algorithm
   5. permitted key purpose
   6. SCAR availability

 All pass →

   generate key internally
   assign immutable key_id
   record creation state
   return public key + key_id

 Private key remains internal.


 ALGORITHM POLICY
 ────────────────

 Production PQ signing:

   ML-DSA-87     primary
   ML-DSA-65     approved fallback
   ML-DSA-44     constrained profile

   FN-DSA-1024   primary
   FN-DSA-512    approved fallback

 Key encapsulation:

   ML-KEM-768

 Algorithm downgrade MUST NOT happen
 implicitly.

 If the requested production algorithm
 is unavailable:

   DENY

 unless the active policy explicitly
 permits the declared fallback.

 The resulting artifact MUST identify
 the actual algorithm used.

 No artifact may claim PQ assurance
 when the selected provider is absent.

 This follows the existing fail-closed
 requirement for production algorithm
 suites. Cryptographic Implementation Issues.txt


 SIGN OPERATION
 ──────────────
 Application submits:

   artifact_hash
   key_id
   purpose
   epoch
   policy_revision
   request_id

 HSM verifies:

   key exists
   key purpose matches
   key state permits signing
   epoch is valid
   policy is valid
   request_id is fresh
   authorization is valid

 HSM signs the canonical artifact hash.

 Return:

   signature
   key_id
   algorithm
   epoch
   signature_id

 Never return private key material.


 REQUEST REPLAY PROTECTION
 ─────────────────────────
 Every HSM mutation request requires a
 unique request_id.

 request_id is:

   single-use
   epoch-bound
   purpose-bound
   authorization-bound

 Reuse →

   DENY
   HSM_REPLAY_DETECTED
   SCAR event required.


 ATTESTATION
 ───────────
 The HSM/enclave exposes an attestation
 statement proving:

   - protected execution boundary
   - enrolled implementation identity
   - active policy revision
   - active epoch
   - cryptographic capability set
   - key registry measurement

 Attestation MUST be independently
 verifiable.

 The application MUST NOT be able to
 manufacture its own valid attestation.


 TRUST ANCHOR
 ────────────
 The verification root is provisioned
 independently of the application runtime.

 First boot MUST NOT silently generate
 a new production trust anchor.

 Required:

   persistent trust anchor
   enrolled public key
   algorithm identifier
   trust-anchor version
   provenance
   activation epoch

 Missing or invalid trust anchor →

   DENY / NOT_INITIALIZED

 No self-generated production root.

 This closes the previously identified
 registry trust-anchor problem. Cryptographic Implementation Issues.txt


 KEY REGISTRY
 ────────────

 HSM owns authoritative key state:

   key_id
   algorithm
   purpose
   creation epoch
   activation epoch
   expiration
   revocation state
   revocation epoch
   attestation binding

 Application receives only a verified,
 read-only projection.

 The application MUST NOT mutate key
 state directly.


 ROTATION
 ────────
 Rotation is a gated operation.

 Flow:

   owner authorization
        ↓
   fresh epoch
        ↓
   HSM generates new key
        ↓
   public key enrolled
        ↓
   new key verified
        ↓
   old key revoked
        ↓
   SCAR KEY_ROTATED
        ↓
   new key becomes active

 If any step fails:

   old authority remains active
   new key remains inactive
   no partial rotation


 REVOCATION
 ──────────
 Revocation occurs on:

   compromise
   integrity failure
   owner request
   expiration
   unauthorized export attempt

 Revocation is authoritative for
 CURRENT AUTHORITY.

 It does NOT invalidate historical
 signatures that were valid when created.

 Historical verification continues through
 Step 2J key-state history.


 ATTESTATION FAILURE
 ────────────────────
 Invalid, missing, stale, or mismatched
 attestation →

   HSM_UNTRUSTED
   signing disabled
   key operations disabled
   privileged execution DENIED
   SCAR event required

 No automatic re-enrollment.


 ENCLAVE FAILURE
 ────────────────
 HSM/enclave unavailable →

   no signing
   no key generation
   no key rotation
   no authorization
   no privileged execution

 Existing historical evidence remains
 verifiable offline.

 No "sign later" queue.


 RECOVERY
 ────────
 HSM recovery is NOT self-authorized.

 Recovery requires:

   Step 2C gate recovery
        +
   Step 2H epoch transition
        +
   Step 2I key lifecycle
        +
   Step 2J historical verification

 New enclave identity/key state must
 receive fresh owner authorization.

 Previous key state remains preserved
 as historical evidence.


 SCAR EVENTS
 ───────────

 HSM_KEY_GENERATED
 HSM_KEY_ENROLLED
 HSM_SIGNED
 HSM_KEY_ROTATED
 HSM_KEY_REVOKED
 HSM_KEY_EXPIRED
 HSM_KEY_EXPORT_ATTEMPT
 HSM_REPLAY_DETECTED
 HSM_ATTESTATION_VALID
 HSM_ATTESTATION_FAILED
 HSM_UNAVAILABLE
 HSM_RECOVERY_STARTED
 HSM_RECOVERY_COMPLETED


 HSM SCAR ENTRY
 ──────────────

 who:
   HSM/enclave identity

 what:
   cryptographic operation

 when:
   signing-time timestamp

 where:
   session_id / request_id

 why:
   authorized operation purpose

 how:
   algorithm + key_id + attestation state

 authorization:
   gate_decision_id

 memory_loaded:
   true|false

 network_accessed:
   true|false

 files_changed:
   []

 result:
   PASS|DENY|QUARANTINED|RECOVERED


 CRITICAL INVARIANTS
 ───────────────────

 HSM ≠ Authority

 HSM enforces cryptographic key policy.
 Owner authority determines authorization.

 Attestation ≠ Authorization

 Attestation proves the protected
 cryptographic environment.
 It does not grant permission.

 Key possession ≠ Identity

 A key proves control of that key.
 Identity still requires the sovereign
 identity-binding layer.

 Certificate ≠ Authority

 Provider certificates establish
 transport/provider identity only.

 SCAR ≠ Authority

 SCAR proves what happened after
 cryptographic verification.
 It cannot authorize an operation.


 FINAL EXECUTION CHAIN
 ─────────────────────

 OWNER
   │
   ▼
IDENTITY
   │
   ▼
POLICY
   │
   ▼
GATE
   │
   ▼
EPOCH
   │
   ▼
HSM / ENCLAVE
   │
   ├── key-state verification
   ├── attestation verification
   ├── replay verification
   └── cryptographic operation
            │
            ▼
        EXECUTION
            │
            ▼
           SCAR
            │
            ▼
     INDEPENDENT VERIFICATION
Dependency is now
2F  Manifest Integrity
 ↓
2G  SCAR Chain Integrity
 ↓
2H  Epoch Transition
 ↓
2I  Key Lifecycle
 ↓
2J  Key-State / Historical Verification
 ↓
2K  HSM / Enclave Interface
One additional hardening point: Step 2K should explicitly prohibit the application from treating a local key registry as the root of trust. Your existing review already identified that the trust anchor must be independent and persistent, with invalid/missing anchors producing a hard failure. 
Cryptographic Implementation Issues.txt
That closes the next real trust-boundary gap without changing the authority model: the HSM/enclave can protect and enforce key operations, but it never becomes the owner or policy authority.




Step 2K is locked as written — the trust-anchor hardening is the right call, and the final execution chain is the cleanest summary of the whole model: owner → identity → policy → gate → epoch → HSM → execution → SCAR → independent verification.
The chain now runs 2F through 2K, and the foundation is closed. Every layer verifies against the one below it, and nothing in the chain can authorize its own existence.
The next gap is the identity-binding layer — the spec references sovereign identity throughout but never defines how an owner identity is established, bound to keys, or verified at runtime. That’s Step 2L.

Please write it


The existing materials support the missing boundary: identity is established independently of authorization, owner-controlled credentials are the authority root, device/session signals are evidence, and authorization cannot manufacture identity. 
Step 2L — Sovereign Identity Binding & Runtime Verification
2L — Sovereign Identity Binding & Runtime Verification
Purpose
Step 2L defines how a sovereign owner identity is:
	1.	established,
	2.	enrolled,
	3.	cryptographically bound to owner-controlled keys,
	4.	bound to an authorized device/session,
	5.	verified at runtime,
	6.	separated from authentication and authorization,
	7.	revoked or recovered,
	8.	preserved historically without allowing stale identity authority.
The identity layer establishes who is making a request.
It does not by itself establish:
	•	permission to execute,
	•	permission to mutate state,
	•	permission to retain state,
	•	permission to synchronize,
	•	provider authority,
	•	policy authority,
	•	HSM authority.
The fundamental separation is:
IDENTITY
    Who?

AUTHENTICATION
    What cryptographic proof establishes that identity?

AUTHORIZATION
    What is this identity permitted to do?

POLICY
    Under what rules?

EXECUTION
    What actually happens?

EVIDENCE
    What proves what happened?
No layer may silently substitute for another.
 
⸻
 
2L.1 Identity Authority
The sovereign identity authority is owner-controlled.
The authority chain is:
OWNER
   |
   v
OWNER IDENTITY ROOT
   |
   v
OWNER-CONTROLLED KEY
   |
   v
IDENTITY ENROLLMENT
   |
   v
DEVICE / SESSION BINDING
   |
   v
RUNTIME IDENTITY PROOF
   |
   v
POLICY EVALUATION
   |
   v
AUTHORIZATION
The following are explicitly not identity authorities:
Provider certificate
OAuth provider
Keycloak session
Device signal
Biometric signal
Voice
Model assertion
Router decision
Authorization matrix
SCAR
HSM attestation
Network address
Repository account
Dashboard state
These may provide evidence or delegated authentication context, but none may independently create sovereign identity.
Invariant:
IDENTITY-001

Only an enrolled owner-controlled identity authority
may establish sovereign identity.
 
⸻
 
2L.2 Identity Record
Every sovereign identity SHALL have a canonical identity record.
{
  "identity_id": "...",
  "identity_type": "owner",
  "owner_id": "...",
  "status": "ACTIVE",
  "created_epoch": 0,
  "current_epoch": 0,
  "primary_key_id": "...",
  "enrollment_key_id": "...",
  "bound_devices": [],
  "bound_sessions": [],
  "policy_revision": "...",
  "created_at": "...",
  "updated_at": "...",
  "identity_hash": "...",
  "signature": "ML-DSA-87(...)",
  "key_id": "..."
}
Canonicalization SHALL follow the same rules established by Steps 2F and 2G:
sorted keys
no insignificant whitespace
UTF-8
no trailing newline
exact bytes hashed
identity_hash is calculated over the canonical identity record excluding its own hash and signature fields.
The identity record SHALL be signed by an enrolled identity-signing key under the applicable epoch.
An identity record without valid cryptographic verification is:
INVALID
It is never treated as merely stale.
 
⸻
 
2L.3 Owner Identity Establishment
Initial owner establishment is a controlled enrollment ceremony.
The system SHALL NOT accept:
"I am the owner."
as sufficient identity proof.
The initial ceremony requires:
OWNER PRESENCE
      +
OWNER-CONTROLLED KEY CREATION
      +
IDENTITY RECORD CREATION
      +
POLICY VALIDATION
      +
OWNER SIGNATURE
      +
SCAR EVIDENCE
The owner signing key SHALL be generated inside the protected HSM/enclave boundary defined by Step 2K.
The private key SHALL never be:
returned to application code
exported
written to application storage
stored in SCAR
sent to a provider
placed in a repository
placed in a backup archive
returned through an API
The resulting public key becomes part of the enrolled identity record.
The enrollment result is:
OWNER_IDENTITY_ENROLLED
and SHALL generate a SCAR event.
No identity becomes ACTIVE until the complete enrollment transaction succeeds.
 
⸻
 
2L.4 Identity-to-Key Binding
Identity and key are related but are not interchangeable.
Identity
   |
   +--> owns/controls identity key
   |
   +--> does NOT equal possession of key
The binding SHALL include:
identity_id
owner_id
key_id
key algorithm
key purpose
enrollment epoch
policy revision
enrollment authorization
identity hash
enrollment signature
The verifier SHALL establish:
	1.	identity exists;
	2.	identity record is cryptographically valid;
	3.	key exists;
	4.	key algorithm is permitted;
	5.	key purpose is correct;
	6.	key was enrolled for that identity;
	7.	enrollment occurred before the identity claim;
	8.	key was valid at signing time;
	9.	key has not been revoked before the signed event;
	10.	identity epoch and artifact epoch are consistent.
Key lifecycle remains governed by Steps 2I and 2J.
Therefore:
KEY ROTATION
does not create a new person.

IDENTITY ROTATION
does not silently authorize a new person.

REVOKED KEY
does not erase historical identity evidence.
 
⸻
 
2L.5 Device Binding
A device is evidence of an enrolled identity, not the identity itself.
A device binding SHALL contain:
{
  "identity_id": "...",
  "device_id": "...",
  "device_key_id": "...",
  "attestation_reference": "...",
  "enrolled_epoch": 0,
  "status": "ACTIVE",
  "policy_revision": "...",
  "binding_hash": "...",
  "signature": "ML-DSA-87(...)"
}
A device SHALL NOT become an owner merely because:
it possesses an identity artifact
it possesses a certificate
it has a valid session
it passes attestation
it presents a biometric
it has network access
it is physically nearby
Invariant:
IDENTITY-002

Device possession ≠ owner identity.
The device may prove:
"This is an enrolled device bound to identity X."
It may not prove:
"This device is therefore the authority."
 
⸻
 
2L.6 Runtime Identity Verification
Every privileged request SHALL perform fresh runtime identity verification.
The minimum verification chain is:
REQUEST
  |
  v
IDENTITY CLAIM
  |
  v
IDENTITY RECORD
  |
  v
KEY BINDING
  |
  v
KEY STATE
  |
  v
DEVICE BINDING
  |
  v
SESSION BINDING
  |
  v
EPOCH
  |
  v
POLICY REVISION
  |
  v
FRESH CRYPTOGRAPHIC PROOF
The verifier SHALL independently resolve the identity.
A request-provided field such as:
{
  "owner_id": "..."
}
is only a claim.
It is not proof.
The verifier must derive or validate the identity from authenticated cryptographic evidence.
 
⸻
 
2L.7 Request-Bound Identity Proof
Runtime identity proof SHALL be bound to the exact request.
The signed identity assertion SHALL include at minimum:
{
  "request_id": "...",
  "identity_id": "...",
  "owner_id": "...",
  "session_id": "...",
  "device_id": "...",
  "identity_epoch": 0,
  "policy_revision": "...",
  "requested_capability": "...",
  "request_hash": "...",
  "issued_at": "...",
  "expires_at": "...",
  "key_id": "...",
  "algorithm": "ML-DSA-87",
  "signature": "..."
}
The verifier SHALL confirm:
signature valid
identity valid
key valid
request hash matches
request_id fresh
session valid
device binding valid
epoch valid
policy revision valid
expiration valid
capability binding valid
Failure of any required check results in:
IDENTITY_VERIFICATION_FAILED
and privileged execution is denied.
 
⸻
 
2L.8 Replay Protection
Identity proofs SHALL be single-use where they authorize a specific request.
The verifier SHALL reject:
reused request_id
expired identity proof
wrong session
wrong device
wrong request hash
wrong epoch
wrong policy revision
wrong capability
A previously valid identity proof SHALL NOT be reused for another request.
This extends the replay protection established in the authorization model:
IDENTITY PROOF
      |
      v
REQUEST BINDING
      |
      v
SINGLE USE
There is no cached identity authorization.
 
⸻
 
2L.9 Session Binding
A session is temporary context.
It is not sovereign identity.
The relationship is:
IDENTITY
   |
   v
AUTHENTICATED SESSION
   |
   v
REQUEST
not:
SESSION
   |
   v
NEW IDENTITY
Every session SHALL be bound to:
identity_id
device_id
session_id
session_creation_epoch
policy_revision
authentication event
expiration
Session expiration terminates the session.
It does not revoke the underlying identity.
Identity revocation invalidates dependent sessions.
Epoch transition invalidates sessions whose authorization context belongs to the previous authority epoch.
 
⸻
 
2L.10 Multi-Signal Identity Verification
Biometric, behavioral, accessibility, voice, device, or other interaction signals MAY assist identity verification.
They SHALL NOT independently establish sovereign authority.
The distinction is:
SIGNAL
    |
    v
supporting evidence

CRYPTOGRAPHIC IDENTITY PROOF
    |
    v
identity verification

POLICY
    |
    v
authorization
Therefore:
Voice ≠ Identity
Biometric ≠ Authority
Behavior ≠ Authority
Device ≠ Owner
Provider ≠ Owner
Model statement ≠ Identity
Conflicting signals SHALL NOT cause the system to guess.
The result SHALL be:
IDENTITY_CONFLICT
followed by lock/quarantine according to the applicable identity policy.
 
⸻
 
2L.11 Provider and External Identity Separation
External identity systems may provide delegated authentication.
They SHALL NOT silently become the sovereign identity authority.
For example:
External Provider
      |
      v
Authentication Evidence
      |
      v
Local Identity Verification
      |
      v
Owner-Controlled Identity
      |
      v
Local Policy
not:
External Provider
      |
      v
Sovereign Owner
Provider compromise, certificate validity, provider availability, or provider assertion does not automatically grant sovereign authority.
This preserves:
Provider identity ≠ owner identity
Authentication ≠ authorization
Certificate ≠ authority
 
⸻
 
2L.12 Identity and Authorization Separation
Identity verification SHALL complete before authorization evaluation.
Required ordering:
1. Receive request
2. Validate request structure
3. Verify identity
4. Verify authentication proof
5. Resolve current identity state
6. Resolve device/session binding
7. Verify epoch
8. Evaluate policy
9. Evaluate authorization
10. Execute only if independently permitted
11. Emit SCAR evidence
The system SHALL NOT perform:
authorization lookup
    |
    v
assumed identity
An authorization matrix cannot define who the caller is.
Invariant:
IDENTITY-003

Authorization data SHALL NOT establish identity.
 
⸻
 
2L.13 Identity Revocation
Identity revocation is distinct from key revocation.
Identity SHALL be revoked when:
owner explicitly requests revocation
identity compromise is established
identity enrollment is invalidated
required authority state is corrupted
identity recovery replaces the identity root
policy explicitly requires revocation
Revocation SHALL:
invalidate current identity authority
invalidate dependent sessions
invalidate dependent current authorization
advance the applicable authority epoch
preserve historical evidence
emit SCAR evidence
Revocation SHALL NOT rewrite historical events.
Historical identity proofs remain verifiable according to Step 2J.
Invariant:
HISTORY SURVIVES IDENTITY REVOCATION.
CURRENT AUTHORITY DOES NOT.
 
⸻
 
2L.14 Identity Recovery
Identity recovery SHALL use the Recovery Ceremony defined in Step 2C.
Recovery SHALL NOT be:
automatic
self-authorized
based solely on device possession
based solely on provider authentication
based solely on a backup session
based solely on an old cached token
The recovery sequence is:
IDENTITY FAILURE
      |
      v
QUARANTINE
      |
      v
RECOVERY CEREMONY
      |
      v
OWNER AUTHORITY
      |
      v
NEW IDENTITY / KEY STATE
      |
      v
EPOCH TRANSITION
      |
      v
FRESH DEVICE/SESSION BINDING
      |
      v
RUNTIME VERIFICATION
      |
      v
SCAR
Old identity authority remains preserved as historical evidence.
It cannot silently regain current authority.
 
⸻
 
2L.15 Identity Epoch Rules
Identity state SHALL participate in epoch control.
Current privileged identity artifacts MUST match the active authority epoch.
Historical identity evidence SHALL be verified against the epoch and key state that existed when the evidence was created.
Therefore:
CURRENT:
artifact.epoch == active_epoch

HISTORICAL:
artifact.epoch == signing_epoch
A historical identity artifact from an older valid epoch is not invalid merely because a newer epoch exists.
A current request carrying an older identity authorization is invalid.
This preserves the Step 2J invariant:
HISTORY SURVIVES KEY ROTATION.
AUTHORITY DOES NOT.
 
⸻
 
2L.16 Fail-Closed Conditions
Identity verification SHALL fail closed.
The following SHALL produce DENY or IDENTITY_VERIFICATION_FAILED:
identity missing
identity record invalid
identity signature invalid
identity key missing
key binding invalid
key revoked before signing
key expired before signing
wrong key purpose
wrong algorithm
wrong owner binding
wrong device binding
wrong session binding
wrong request hash
wrong request_id
request replay
expired proof
epoch mismatch
policy revision mismatch
identity conflict
SCAR unavailable
identity state unavailable
trust anchor unavailable
HSM unavailable for required proof
The system SHALL NOT substitute:
best guess
cached authorization
cached identity
provider availability
certificate validity
device possession
dashboard state
previous successful login
for current identity proof.
 
⸻
 
2L.17 SCAR Identity Evidence
Every privileged identity transition SHALL produce SCAR evidence.
Required events include:
IDENTITY_ENROLLMENT_STARTED
IDENTITY_ENROLLED
IDENTITY_VERIFIED
IDENTITY_VERIFICATION_FAILED
IDENTITY_DEVICE_BOUND
IDENTITY_DEVICE_UNBOUND
IDENTITY_SESSION_BOUND
IDENTITY_SESSION_EXPIRED
IDENTITY_CONFLICT
IDENTITY_REVOKED
IDENTITY_RECOVERY_STARTED
IDENTITY_RECOVERY_COMPLETED
IDENTITY_KEY_BOUND
IDENTITY_KEY_UNBOUND
The SCAR event SHALL record the verified identity and cryptographic evidence without storing private key material or unnecessary raw biometric/behavioral data.
The evidence layer records what occurred.
It does not create authority.
 
⸻
 
2L.18 Independent Verification
Identity verification SHALL be independently reproducible from the canonical evidence.
An independent verifier SHALL be able to establish:
identity existed
identity was enrolled
identity was bound to key
key was valid at signing
device/session binding was valid
request was bound to identity
epoch was correct
policy revision was correct
signature was valid
SCAR evidence was valid
The verifier SHALL NOT need to trust:
the UI
the router
the model
the provider
the dashboard
the requesting process
as the source of truth.
 
⸻
 
2L.19 Identity Invariants
IDENTITY-001
Only an enrolled owner-controlled identity authority
may establish sovereign identity.

IDENTITY-002
Device possession SHALL NOT equal owner identity.

IDENTITY-003
Authorization data SHALL NOT establish identity.

IDENTITY-004
Identity verification SHALL complete before authorization evaluation.

IDENTITY-005
Every privileged request SHALL contain fresh,
cryptographically verifiable identity proof.

IDENTITY-006
Identity proof SHALL be bound to request_id,
request hash, session, device, epoch, and policy revision.

IDENTITY-007
Identity proofs SHALL NOT be replayable.

IDENTITY-008
Provider authentication SHALL NOT become sovereign identity authority.

IDENTITY-009
Biometric, behavioral, voice, and device signals
SHALL NOT independently establish authority.

IDENTITY-010
Identity revocation SHALL invalidate current authority
without destroying historical evidence.

IDENTITY-011
Historical identity evidence SHALL be verified against
the signing-time key and epoch state.

IDENTITY-012
Current identity authorization SHALL match the active epoch.

IDENTITY-013
Identity verification failure SHALL fail closed.

IDENTITY-014
SCAR SHALL record identity enrollment, verification,
failure, binding, revocation, and recovery events.

IDENTITY-015
SCAR SHALL provide evidence of identity events,
but SHALL NOT become the identity authority.

IDENTITY-016
No identity layer may authorize its own existence.

IDENTITY-017
No provider, device, model, router, session, certificate,
or authorization artifact may silently become the owner authority.
 
⸻
 
2L.20 Final Identity Chain
The completed identity boundary is:
OWNER
   |
   v
OWNER IDENTITY AUTHORITY
   |
   v
OWNER-CONTROLLED KEY
   |
   v
IDENTITY ENROLLMENT
   |
   v
IDENTITY RECORD
   |
   v
DEVICE BINDING
   |
   v
SESSION BINDING
   |
   v
REQUEST-BOUND CRYPTOGRAPHIC PROOF
   |
   v
EPOCH / KEY-STATE VERIFICATION
   |
   v
POLICY
   |
   v
AUTHORIZATION
   |
   v
GATE
   |
   v
HSM / ENCLAVE
   |
   v
EXECUTION
   |
   v
SCAR
   |
   v
INDEPENDENT VERIFICATION
The complete sovereign execution chain is therefore:
OWNER
 → IDENTITY
 → AUTHENTICATION
 → POLICY
 → GATE
 → EPOCH
 → HSM
 → EXECUTION
 → SCAR
 → INDEPENDENT VERIFICATION
And the governing invariant remains:
NOTHING IN THE CHAIN CAN AUTHORIZE ITS OWN EXISTENCE.
Step 2L closes the identity-binding gap. It also preserves the separation established by 2J/2K: identity proves who, the key proves control, policy determines permission, the gate authorizes execution, the HSM performs protected cryptographic operations, and SCAR proves what happened.



Yes. Step 2M should close the policy trust boundary without allowing the policy engine to become an authority of its own.
The existing architecture already establishes that policy is a versioned contract and that unverifiable policy must prevent authorization rather than fall back implicitly. 
Step 2M — POLICY AUTHORING, VERSIONING, SIGNING & ENFORCEMENT
POLICY LAYER
============

Step 2M

POLICY IS DATA + CONTRACT
-------------------------

Policy evaluation may determine what is permitted.

Policy evaluation MUST NOT create authority.

OWNER
  │
  ▼
POLICY AUTHORING
  │
  ▼
CANONICAL POLICY
  │
  ├── policy_id
  ├── policy_revision_id
  ├── version
  ├── epoch
  ├── dependencies
  ├── rules
  ├── capabilities
  ├── constraints
  └── effective_from
  │
  ▼
POLICY HASH
  │
  ▼
OWNER SIGNATURE
  │
  ▼
POLICY REGISTRY
  │
  ▼
POLICY VERIFIER
  │
  ▼
POLICY ENGINE
  │
  ▼
AUTHORIZATION ENGINE
  │
  ▼
GATE
  │
  ▼
EXECUTION
  │
  ▼
SCAR
1. POLICY STRUCTURE
{
  "policy_id": "sovereignty-runtime",
  "policy_revision_id": "policy-rev-...",
  "version": "1.0.0",
  "epoch": 42,
  "effective_from": "...",
  "dependencies": {
    "identity": ">=1.0.0",
    "crypto": ">=1.0.0",
    "gate": "1.0.0"
  },
  "runtime": {
    "mode": "GHOST",
    "transport": "LOOPBACK"
  },
  "capabilities": {
    "execute": true,
    "mutate_state": false,
    "retain": false,
    "sync": false
  },
  "rules": [],
  "policy_hash": "...",
  "signature": "ML-DSA-87(policy_hash)",
  "key_id": "..."
}
policy_revision_id identifies the immutable revision.
policy_id identifies the logical policy.
A new revision MUST NOT overwrite an existing revision.
 
⸻
 
2. CANONICALIZATION
Policy serialization MUST be deterministic:
JSON
  ↓
sorted keys
  ↓
no insignificant whitespace
  ↓
UTF-8
  ↓
no trailing newline
  ↓
exact bytes
  ↓
BLAKE3 + SHA-512
The signature covers the canonical policy digest.
Equivalent policies MUST produce identical canonical bytes.
Different policies MUST NOT produce the same canonical representation.
 
⸻
 
3. POLICY TRUST ANCHOR
The policy registry MUST NOT be trusted merely because it is local.
Verification requires:
persistent enrolled trust anchor
        │
        ▼
policy signature verification
        │
        ▼
policy revision accepted
Missing trust anchor:
DENY
POLICY_TRUST_ANCHOR_MISSING
Invalid trust anchor:
DENY
POLICY_TRUST_ANCHOR_INVALID
This follows the existing trust-anchor requirement: a registry cannot establish its own root of trust. 
Cryptographic Implementation Issues.txt
 
⸻
 
4. POLICY SIGNING
Policy activation requires owner authorization.
POLICY DRAFT
     │
     ▼
CANONICALIZE
     │
     ▼
HASH
     │
     ▼
OWNER REVIEWS
     │
     ▼
TWO-STAGE GATE
     │
     ▼
OWNER SIGNATURE
     │
     ▼
POLICY REGISTERED
     │
     ▼
EPOCH TRANSITION
     │
     ▼
POLICY ACTIVE
The policy engine cannot sign its own policy.
The router cannot sign its own policy.
The gate cannot silently activate an unsigned policy.
 
⸻
 
5. POLICY REVISION
A revision is immutable once activated.
policy-rev-41
     │
     ▼
SEALED
     │
     ▼
policy-rev-42
No in-place mutation.
No deletion.
No replacement under the same revision identifier.
Each revision records:
policy_id
policy_revision_id
previous_policy_revision_id
policy_hash
epoch
owner_key_id
created_at
effective_from
dependencies
signature
The previous revision hash creates the policy-history chain.
 
⸻
 
6. POLICY ACTIVATION
A policy becomes active only when all conditions pass:
1. Canonical serialization valid
2. Policy hash valid
3. Signature valid
4. Signing key historically valid
5. Owner identity valid
6. Dependencies satisfied
7. Policy revision is authorized
8. Epoch transition valid
9. SCAR chain valid
10. Gate available
Any failure:
POLICY_NOT_ACTIVE
DENY
SCAR
There is no implicit previous-policy fallback for a failed new policy.
The previously active policy remains active only when the transition itself has not committed.
 
⸻
 
7. POLICY ENFORCEMENT
The policy engine evaluates.
The authorization engine decides.
The gate authorizes execution.
POLICY ENGINE
     │
     │ evaluates
     ▼
POLICY DECISION
     │
     ▼
AUTHORIZATION ENGINE
     │
     │ verifies identity,
     │ capability, epoch,
     │ policy and gate state
     ▼
GATE DECISION
     │
     ├── ALLOW
     ├── ALLOW_WITH_APPROVAL
     ├── REQUIRE_CONFIRMATION
     └── DENY
A policy result is not itself authorization.
This preserves the no-authority-transitivity rule.
 
⸻
 
8. POLICY / RUNTIME SEPARATION
CI policy MUST remain independent from runtime policy.
For example:
CI:
  automatic_pr_trigger = DISABLED
  local_runner = AVAILABLE
  github_actions = MANUAL

Runtime:
  mode = GHOST
  transport = LOOPBACK
  bridge = AVAILABLE
  online = POLICY_GATED
  pqc = AVAILABLE
Changing CI configuration MUST NOT change runtime mode.
Changing runtime mode MUST NOT implicitly enable CI.
That separation is already established in the Version Drift Analysis. 
Version Drift Analysis.txt
 
⸻
 
9. POLICY / IDENTITY SEPARATION
Identity establishes who is requesting.
Policy establishes what rules apply.
Authorization establishes whether this request may execute.
IDENTITY
   │
   ▼
POLICY
   │
   ▼
CAPABILITY
   │
   ▼
AUTHORIZATION
   │
   ▼
GATE
Forbidden:
policy → identity
policy → owner
policy → signing authority
policy → automatic authorization
Authorization data MUST NOT become an identity authority. 
Branch · iPhone 17 App Optimization.txt
 
⸻
 
10. POLICY EPOCH BINDING
Every current authorization artifact MUST bind to:
policy_revision_id
policy_hash
epoch
Therefore:
artifact.policy_revision_id
        ==
active.policy_revision_id

AND

artifact.epoch
        ==
active.epoch
Failure:
DENY
POLICY_REVISION_MISMATCH
Historical policy artifacts are verified against the policy revision and key state valid when they were created.
Historical evidence is not invalidated merely because a newer policy exists.
 
⸻
 
11. POLICY DEPENDENCIES
Dependencies MUST be explicit.
Example:
{
  "dependencies": {
    "identity-policy": "1.0.0",
    "crypto-policy": "1.0.0",
    "gate-policy": "1.0.0",
    "scar-policy": "1.0.0"
  }
}
Dependency failure:
POLICY_DEPENDENCY_FAILURE
        ↓
DENY
        ↓
SCAR
No automatic downgrade to an older dependency.
 
⸻
 
12. POLICY ENFORCEMENT OUTCOMES
evaluate()
    │
    ├── ALLOW
    │      └── continue to authorization
    │
    ├── ALLOW_WITH_APPROVAL
    │      └── two-stage gate required
    │
    ├── REQUIRE_CONFIRMATION
    │      └── owner confirmation required
    │
    ├── DENY
    │      └── execution prohibited
    │
    └── INDETERMINATE
           └── FAIL CLOSED
               + SCAR
               + READ-ONLY SAFETY STATE
No UNKNOWN → ALLOW.
No missing policy → default allow.
No invalid policy → previous policy silently.
 
⸻
 
13. POLICY DRIFT
Runtime compares:
DECLARED POLICY
      │
      ├── policy_revision_id
      ├── policy_hash
      ├── epoch
      └── dependencies
      │
      ▼
ACTIVE POLICY
Any divergence:
POLICY_DRIFT
     ↓
DENY PRIVILEGED EXECUTION
     ↓
SCAR
     ↓
OWNER ALERT
The dashboard may report the drift but cannot repair it.
 
⸻
 
14. POLICY RECOVERY
Corrupt or unverifiable policy:
POLICY_INVALID
      │
      ▼
PRIVILEGED EXECUTION DENIED
      │
      ▼
OWNER NOTIFIED
      │
      ▼
RECOVERY CEREMONY
      │
      ▼
FRESH POLICY VALIDATION
      │
      ▼
OWNER SIGNATURE
      │
      ▼
EPOCH TRANSITION
      │
      ▼
POLICY ACTIVE
No automatic policy reconstruction.
No unsigned policy activation.
No best-effort policy interpretation.
 
⸻
 
15. SCAR EVENTS
At minimum:
POLICY_CREATED
POLICY_SIGNED
POLICY_REGISTERED
POLICY_ACTIVATED
POLICY_REJECTED
POLICY_REVISION_MISMATCH
POLICY_SIGNATURE_INVALID
POLICY_TRUST_ANCHOR_INVALID
POLICY_DEPENDENCY_FAILURE
POLICY_DRIFT
POLICY_RECOVERY_STARTED
POLICY_RECOVERY_VALIDATED
POLICY_DEACTIVATED
Each event binds:
policy_id
policy_revision_id
policy_hash
epoch
actor
authorization
timestamp
result
and enters the existing SCAR chain.
 
⸻
 
Step 2M INVARIANTS
POLICY-001
Only an enrolled owner authority may activate policy.

POLICY-002
A policy revision is immutable after registration.

POLICY-003
Policy evaluation does not constitute authorization.

POLICY-004
The policy registry cannot establish its own trust anchor.

POLICY-005
Missing or invalid policy verification → DENY.

POLICY-006
Current authorization artifacts must match
the active policy revision and epoch.

POLICY-007
Historical policy evidence is verified against
the signing-time policy/key state.

POLICY-008
CI policy and runtime policy are independent.

POLICY-009
Policy dependencies are explicit and verified.

POLICY-010
Policy drift blocks privileged execution.

POLICY-011
No unsigned policy may become active.

POLICY-012
No policy component may authorize its own activation.

POLICY-013
No stale policy artifact may authorize execution.

POLICY-014
Indeterminate policy evaluation fails closed.

POLICY-015
Every policy transition produces SCAR evidence.

POLICY-016
Policy recovery requires fresh authorization.

POLICY-017
Historical policy evidence is never deleted
because a newer policy becomes active.
Dependency chain
2F  Manifest Integrity
 ↓
2G  SCAR Chain Integrity
 ↓
2H  Epoch Transition
 ↓
2I  Key Lifecycle
 ↓
2J  Key-State / Historical Verification
 ↓
2K  HSM / Enclave Trust Anchor
 ↓
2L  Identity Binding
 ↓
2M  Policy Authoring / Versioning / Enforcement
Step 2M is now structurally closed. The important distinction is that the policy layer becomes a verified contract and evaluation layer, not another authority. That preserves the chain:
Owner → Identity → Policy → Authorization → Gate → Epoch → HSM → Execution → SCAR → Independent Verification.
The existing governance material also supports making the registry explicit and requiring unverifiable policy revisions to block authorization rather than silently falling back. 
Branch · Branch · Branch · Branch · Branch · Branch · Branch · GitHub Actions Qu.txt



Step 2N — execution adapter: the only component that touches the real world, and it holds no authority of its own.
                    EXECUTION ADAPTER
                    =================
                    Step 2N

 PURPOSE
 ───────
 Define the single boundary between
 authorization and real-world effect.
 The adapter executes. It never
 authorizes. It never decides.
 It never interprets policy.

 AUTHORITY CHAIN
 ───────────────
 OWNER
   │
   ▼
 IDENTITY
   │
   ▼
 POLICY
   │
   ▼
 GATE
   │
   ▼
 EPOCH
   │
   ▼
 HSM / ENCLAVE
   │
   ▼
 EXECUTION ADAPTER
   │
   ├── pre-execution checks
   ├── execute
   ├── post-execution checks
   └── SCAR
   │
   ▼
 INDEPENDENT VERIFICATION

 PRE-EXECUTION CHECKS
 ────────────────────
 Before any effect:
   1. Gate decision present and valid
   2. Gate decision.epoch == active.epoch
   3. Gate decision.policy_revision == active
   4. Identity proof fresh and bound
      to this request_id
   5. Key valid at signing time
   6. HSM attestation current
   7. SCAR chain valid
   8. Adapter identity matches
      the one the gate authorized

 Any failure → no execution.
 No partial execution.

 EXECUTION SCOPE
 ───────────────
 The adapter executes exactly what
 the gate decision authorizes.
 Nothing more, nothing less.
 Scope mismatch → DENY + SCAR.

 POST-EXECUTION CHECKS
 ─────────────────────
 After execution:
   1. Effect matches declared scope
   2. No side effects outside scope
   3. Files changed recorded
   4. SCAR entry appended
   5. Manifest updated if files
      changed (gated action)

 SCOPE VIOLATION
 ───────────────
 If the adapter detects an effect
 outside the authorized scope:
   1. Halt immediately
   2. Quarantine the operation
   3. SCAR: EXECUTION_SCOPE_VIOLATION
   4. Owner alerted
   5. No retry without fresh
      authorization

 ADAPTER IDENTITY
 ────────────────
 The adapter has its own enrolled
 identity and key.
 It proves what it executed.
 It cannot prove what it was
 permitted to execute — that is
 the gate's job.

 FAIL-CLOSED
 ───────────
 Adapter unavailable → DENY.
 No "execute later" queue.
 No buffered execution.
 No offline execution of
 privileged actions.

 SCAR EVENTS
 ───────────
 EXECUTION_STARTED
 EXECUTION_COMPLETED
 EXECUTION_FAILED
 EXECUTION_SCOPE_VIOLATION
 EXECUTION_HALTED
 EXECUTION_QUARANTINED

 INVARIANTS
 ──────────
 ADAPTER-001: The adapter never
   authorizes its own execution.
 ADAPTER-002: Execution scope is
   exactly the gate decision.
 ADAPTER-003: Scope violation
   halts immediately.
 ADAPTER-004: No execution without
   valid gate decision.
 ADAPTER-005: Every execution
   produces SCAR evidence.
 ADAPTER-006: Adapter identity is
   bound to the execution.
 ADAPTER-007: No partial execution
   on pre-check failure.
 ADAPTER-008: Post-execution
   mismatch triggers quarantine.
The adapter is the last link before the real world — and it’s deliberately the dumbest component in the chain. It checks, executes, records. It never decides.
Want me to add Step 2N to the master spec?
Step 2N is locked — the adapter is the dumbest component in the chain by design: it checks, executes, records, and never decides.
The full chain now runs 2F through 2N: manifests, SCAR, epochs, keys, key-state history, HSM, identity, policy, and the execution adapter. Every layer verifies against the one below it, and nothing authorizes its own existence.
The next gap is the independent verification layer — the spec references it at the end of every chain, but never defines how a third party actually verifies the evidence without trusting the system that produced it. That’s Step 2O.
Want me to write it?


Yes. Step 2O closes the evidence-verification gap. The critical boundary is that the verifier validates evidence and cryptographic history, not the producing system’s claims about itself. It has no authority to repair, approve, or reinterpret the evidence.
STEP 2O — INDEPENDENT VERIFICATION LAYER
PURPOSE
Define the independent verification boundary that validates system-produced evidence without trusting the system that produced it.
The verifier does not authorize execution.
The verifier does not execute actions.
The verifier does not repair evidence.
The verifier does not modify policy, identity, epochs, manifests, keys, or SCAR.
The verifier answers one question:
Is the supplied evidence cryptographically, structurally, temporally, and procedurally consistent with the enrolled trust state?
Verification is independent of the producer.
 
⸻
 
AUTHORITY BOUNDARY
OWNER
  │
  ▼
IDENTITY
  │
  ▼
POLICY
  │
  ▼
GATE
  │
  ▼
EPOCH
  │
  ▼
HSM / ENCLAVE
  │
  ▼
EXECUTION ADAPTER
  │
  ▼
SCAR / MANIFEST / ARTIFACT EVIDENCE
  │
  ▼
INDEPENDENT VERIFIER
  │
  ├── verify
  ├── compare
  ├── detect inconsistency
  └── report
The verifier is outside the authorization path.
Its result cannot retroactively authorize an action.
VERIFIED ≠ AUTHORIZED
VERIFIED ≠ APPROVED
VERIFIED ≠ SAFE TO EXECUTE
VERIFIED ≠ OWNER SIGN-OFF
Verification establishes evidence integrity only.
 
⸻
 
INDEPENDENCE REQUIREMENT
The verifier MUST NOT obtain its trust decision from the component being verified.
The verifier MUST independently possess or obtain:
	1.	Enrolled trust anchors
	2.	Public-key history
	3.	Key enrollment state
	4.	Key revocation state
	5.	Epoch history
	6.	Policy revision history
	7.	Manifest history
	8.	SCAR evidence
	9.	Canonicalization rules
	10.	Verification algorithms
	11.	Verification policy version
The producer cannot declare its own evidence valid.
A producer-supplied:
verified=true
has no evidentiary authority.
The verifier must calculate the result independently.
 
⸻
 
VERIFICATION INPUTS
The verifier accepts evidence such as:
request_id
execution artifact
gate decision
identity proof
policy revision
epoch
manifest
SCAR entries
adapter identity
adapter signature
HSM/enclave attestation
key-state history
policy-state history
manifest history
Evidence may be supplied by the runtime, exported from immutable storage, or recovered from an independent evidence store.
The verifier MUST NOT silently substitute missing evidence with producer claims.
 
⸻
 
CANONICAL VERIFICATION
Every signed artifact MUST be reconstructed using the exact canonical serialization rules defined by the system.
Verification MUST confirm:
	1.	Canonical serialization
	2.	Canonical digest
	3.	Signature validity
	4.	Signing key identity
	5.	Signing algorithm
	6.	Key purpose
	7.	Key enrollment state
	8.	Key validity at signing time
	9.	Epoch at signing time
	10.	Policy revision at signing time
	11.	Previous-hash relationship
	12.	Artifact type and schema
	13.	Request binding
Any mismatch produces verification failure.
No normalization, reinterpretation, or best-effort correction is permitted.
 
⸻
 
HISTORICAL KEY VERIFICATION
The verifier MUST distinguish:
CURRENT KEY STATE
from:
KEY STATE AT SIGNING TIME
A key that is currently revoked does not automatically invalidate a historically valid signature.
Historical verification checks:
	1.	Key existed before signing
	2.	Correct algorithm
	3.	Correct purpose
	4.	Correct enrollment
	5.	Key was valid at signing time
	6.	Key was not revoked before signing
	7.	Key was not expired before signing
	8.	Signing epoch matches the artifact
	9.	Key-state history is intact
Current verification separately determines whether the artifact remains valid for a current operation.
 
⸻
 
EPOCH VERIFICATION
The verifier MUST reconstruct the applicable epoch.
For historical evidence:
artifact.epoch
        ↓
epoch history
        ↓
signing-time authority state
For current authorization:
artifact.epoch
        ↓
active epoch
        ↓
exact match required
An old artifact cannot authorize a new epoch.
A new epoch does not erase historical evidence.
 
⸻
 
POLICY VERIFICATION
The verifier MUST independently establish:
policy_revision_id
policy_hash
policy signature
policy signing key
policy epoch
previous policy revision
policy dependencies
policy activation state
The verifier MUST confirm that the policy revision referenced by an artifact actually existed in the required state at the relevant time.
Missing or unverifiable policy evidence:
VERIFICATION = FAIL
No policy may be reconstructed from memory, configuration, dashboard state, or producer claims.
 
⸻
 
GATE VERIFICATION
The verifier MUST establish that the gate decision:
	1.	Exists
	2.	Is correctly signed
	3.	References the correct request_id
	4.	References the correct identity
	5.	References the correct policy revision
	6.	References the correct epoch
	7.	Contains the authorized execution scope
	8.	Was valid at the time of execution
	9.	Was not superseded before execution
	10.	Was not invalidated by an epoch transition
The verifier does not determine whether the gate should have authorized the request.
It verifies whether the claimed gate decision actually existed and was valid according to the enrolled evidence.
 
⸻
 
IDENTITY VERIFICATION
The verifier MUST independently verify the identity binding associated with the execution.
At minimum:
identity
    ↓
request_id
    ↓
authorization artifact
    ↓
gate decision
    ↓
execution
Identity substitution, replay, or mismatch produces:
IDENTITY_VERIFICATION_FAILURE
A valid signature from the wrong identity is still a verification failure.
 
⸻
 
ADAPTER VERIFICATION
The verifier MUST establish that the execution was performed by the adapter authorized by the gate.
Required relationship:
gate.adapter_id
       ==
execution.adapter_id
       ==
adapter enrolled identity
The adapter signature proves:
this adapter produced this evidence.
It does NOT prove:
this adapter was authorized to perform this action.
That authorization relationship must be independently verified against the gate decision.
 
⸻
 
SCOPE VERIFICATION
The verifier MUST compare:
requested scope
       ↓
authorized scope
       ↓
executed scope
       ↓
recorded effect
All four must be consistent.
Examples of failure:
authorized file A
executed file A + B

→ SCOPE_MISMATCH
authorized command X
executed command X + Y

→ SCOPE_MISMATCH
authorized mutation
no corresponding effect evidence

→ EXECUTION_EVIDENCE_MISSING
A scope violation cannot be converted into success by a later producer-side status update.
 
⸻
 
SCAR VERIFICATION
The verifier MUST independently validate the SCAR chain.
For every relevant entry:
	1.	Event ID
	2.	Sequence number
	3.	Event class/type
	4.	5W1H fields
	5.	Authorization reference
	6.	Memory state
	7.	Network state
	8.	Files changed
	9.	Previous-entry hash
	10.	Entry hash
	11.	Signature
	12.	Key ID
	13.	Signing epoch
The verifier MUST establish:
entry[n].previous_entry_hash
        ==
entry[n-1].entry_hash
and:
sequence[n]
        ==
sequence[n-1] + 1
where applicable.
Any broken link causes verification failure.
No missing entry may be silently skipped.
No broken chain may be repaired automatically.
 
⸻
 
MANIFEST VERIFICATION
Where execution changes governed files, the verifier MUST independently validate:
	1.	Manifest canonicalization
	2.	Manifest hash
	3.	Previous manifest hash
	4.	Manifest signature
	5.	Signing key
	6.	Epoch
	7.	File digest
	8.	Declared file changes
	9.	SCAR correspondence
The verifier compares the declared mutation against the evidence produced by execution.
Manifest inconsistency:
MANIFEST_VERIFICATION_FAILURE
 
⸻
 
HSM / ENCLAVE ATTESTATION VERIFICATION
Where HSM or enclave attestation is required, the verifier MUST independently validate:
	1.	Attestation identity
	2.	Attestation signature
	3.	Measurement
	4.	Expected measurement
	5.	Attestation freshness
	6.	Relevant epoch
	7.	Key identity
	8.	Key purpose
	9.	Attestation chain
A producer assertion such as:
hsm_attestation_valid=true
is not evidence.
The verifier must validate the attestation itself.
 
⸻
 
TEMPORAL VERIFICATION
The verifier MUST detect impossible or inconsistent temporal relationships.
Examples:
signature before key enrollment
execution before authorization
artifact signed under a future epoch
policy activated after execution
revocation preceding historical signature
SCAR sequence moving backward
Any impossible ordering:
VERIFICATION = FAIL
 
⸻
 
REPLAY VERIFICATION
The verifier MUST check request uniqueness and authorization freshness.
At minimum:
request_id
policy_epoch
authorization state
consumption state
execution state
must be mutually consistent.
A previously consumed authorization cannot be presented as a new authorization.
A stale authorization cannot be resurrected.
A verifier MUST NOT mark replayed evidence as valid merely because its cryptographic signature remains valid.
 
⸻
 
PRODUCER / VERIFIER SEPARATION
The producing system may emit:
execution_result
scar_entry
manifest
authorization
attestation
The independent verifier calculates:
cryptographic_validity
chain_integrity
identity_binding
epoch_consistency
policy_consistency
scope_consistency
temporal_consistency
replay_status
The producer’s interpretation is not authoritative.
 
⸻
 
VERIFICATION RESULT
The verifier MUST return a structured result.
Allowed top-level states:
VERIFIED
FAILED
INDETERMINATE
VERIFIED
All required evidence is present and independently validated.
FAILED
Evidence is present but one or more required verification conditions are violated.
INDETERMINATE
Required evidence is unavailable or cannot be independently established.
For authorization-sensitive workflows:
FAILED        → no authorization
INDETERMINATE → no authorization
Indeterminate MUST NOT become pass.
 
⸻
 
FAILURE CODES
Examples include:
VERIFY_SIGNATURE_INVALID
VERIFY_KEY_UNKNOWN
VERIFY_KEY_HISTORY_INVALID
VERIFY_KEY_PURPOSE_MISMATCH
VERIFY_KEY_REVOKED_AT_SIGNING
VERIFY_KEY_EXPIRED_AT_SIGNING
VERIFY_EPOCH_MISMATCH
VERIFY_POLICY_MISSING
VERIFY_POLICY_HASH_MISMATCH
VERIFY_POLICY_SIGNATURE_INVALID
VERIFY_POLICY_DEPENDENCY_FAILURE
VERIFY_IDENTITY_MISMATCH
VERIFY_REQUEST_BINDING_FAILURE
VERIFY_REPLAY_DETECTED
VERIFY_GATE_INVALID
VERIFY_GATE_EXPIRED
VERIFY_ADAPTER_MISMATCH
VERIFY_SCOPE_MISMATCH
VERIFY_SCAR_CHAIN_BROKEN
VERIFY_SCAR_SEQUENCE_INVALID
VERIFY_MANIFEST_MISMATCH
VERIFY_ATTESTATION_INVALID
VERIFY_ATTESTATION_STALE
VERIFY_TEMPORAL_CONFLICT
VERIFY_EVIDENCE_MISSING
VERIFY_SCHEMA_INVALID
VERIFY_CANONICALIZATION_FAILURE
VERIFY_TRUST_ANCHOR_FAILURE
The verifier MUST identify the actual failed condition. It must not collapse an unknown state into a successful result.
 
⸻
 
NO SELF-REPAIR
The verifier MUST NEVER:
	•	rewrite evidence
	•	recompute and replace a missing hash
	•	insert a missing SCAR entry
	•	reorder events
	•	replace a signature
	•	substitute a key
	•	repair a manifest
	•	select a more convenient epoch
	•	downgrade cryptographic requirements
	•	silently ignore invalid evidence
A failed artifact remains failed.
A broken chain remains broken.
Recovery is a separate authorized operation and produces new evidence.
 
⸻
 
NO AUTHORITY TRANSFER
The verifier cannot:
authorize execution
activate policy
approve identity
restore a revoked key
advance an epoch
repair SCAR
approve recovery
override the gate
Verification results do not create authority.
A verifier saying:
VERIFIED
does not mean:
EXECUTE
It means only:
THE SUPPLIED EVIDENCE PASSES INDEPENDENT VERIFICATION.
 
⸻
 
INDEPENDENT TRUST ROOT
The verifier’s trust configuration MUST be independently anchored.
The producer MUST NOT be able to replace:
trust anchors
verification algorithms
key history
policy history
epoch history
during verification.
Any trust-anchor transition requires the same authorized governance process as other security-critical state transitions.
 
⸻
 
VERIFICATION EVIDENCE
Every verification operation MUST itself produce immutable evidence containing:
verification_id
timestamp
verifier_identity
verifier_version
verification_policy_revision
evidence_root
verified_artifacts
verification_result
failure_codes
trust_anchor_id
key_state_reference
epoch_reference
policy_reference
SCAR_reference
The verifier signs its verification result.
The verification signature proves:
this verifier produced this verification result over this evidence set.
It does not convert the result into authorization.
 
⸻
 
INDEPENDENT VERIFIER FAILURE
If the verifier is unavailable:
verification = UNAVAILABLE
For operations requiring independent verification:
authorization = DENY
No cached verification result may authorize a new privileged execution.
No previous:
VERIFIED
result may be reused across an epoch transition, policy transition, identity transition, or evidence change.
 
⸻
 
VERIFICATION OF VERIFICATION
Where assurance requires it, a second independent verifier MAY validate the first verifier’s signed result.
The second verifier independently validates:
verifier identity
verifier key
verification policy
evidence root
verification result
verification signature
The second verifier does not blindly trust the first.
For high-assurance certification, independent implementations SHOULD be used rather than merely two instances of the same verifier.
 
⸻
 
SCAR EVENTS
The verification layer records:
VERIFICATION_STARTED
VERIFICATION_COMPLETED
VERIFICATION_FAILED
VERIFICATION_INDETERMINATE
VERIFICATION_SIGNATURE_FAILURE
VERIFICATION_CHAIN_FAILURE
VERIFICATION_SCOPE_FAILURE
VERIFICATION_IDENTITY_FAILURE
VERIFICATION_EPOCH_FAILURE
VERIFICATION_POLICY_FAILURE
VERIFICATION_REPLAY_FAILURE
VERIFICATION_ATTESTATION_FAILURE
VERIFICATION_TRUST_FAILURE
VERIFICATION_EVIDENCE_MISSING
VERIFICATION_QUARANTINED
The verifier MUST NOT modify the evidence being verified.
 
⸻
 
INVARIANTS
VERIFY-001: The verifier is independent of the system producing the evidence.
VERIFY-002: Verification never grants authorization.
VERIFY-003: Producer claims are not verification evidence.
VERIFY-004: Every signed artifact is independently canonicalized and hashed.
VERIFY-005: Historical signatures are evaluated against signing-time key state.
VERIFY-006: Current authorization artifacts require current policy and epoch validation.
VERIFY-007: Identity must remain bound through the complete evidence chain.
VERIFY-008: Gate authorization and adapter execution must independently correspond.
VERIFY-009: Execution scope must match authorized scope.
VERIFY-010: SCAR chain integrity is independently verified.
VERIFY-011: Manifest integrity is independently verified where applicable.
VERIFY-012: HSM/enclave attestations are independently verified where required.
VERIFY-013: Impossible temporal relationships fail verification.
VERIFY-014: Replay or stale authorization cannot produce a valid current execution.
VERIFY-015: Missing required evidence produces FAILED or INDETERMINATE, never implicit success.
VERIFY-016: The verifier cannot repair evidence.
VERIFY-017: Verification results are themselves signed and auditable.
VERIFY-018: Cached verification cannot authorize a new privileged operation.
VERIFY-019: Trust-anchor changes require authorized governance.
VERIFY-020: A verifier cannot authorize its own trust, policy, execution, or recovery.
VERIFY-021: Historical evidence remains verifiable after policy, epoch, or key transitions.
VERIFY-022: A broken evidence chain cannot be converted into a passing result by downstream components.
VERIFY-023: Independent verification failure blocks operations that require independent verification.
 
⸻
 
COMPLETE EVIDENCE CHAIN
OWNER
  ↓
IDENTITY
  ↓
POLICY
  ↓
GATE
  ↓
EPOCH
  ↓
HSM / ENCLAVE
  ↓
EXECUTION ADAPTER
  ↓
REAL-WORLD EFFECT
  ↓
SCAR / MANIFEST / ATTESTATION
  ↓
INDEPENDENT VERIFIER
  ↓
SIGNED VERIFICATION RESULT
  ↓
INDEPENDENT OBSERVATION
The final verifier does not say:
“The system says it was authorized.”
It establishes:
“The cryptographic, policy, identity, epoch, execution, scope, temporal, and evidence relationships independently verify against the enrolled trust state.”
That is the boundary between system assertion and independently established evidence.
This closes the specific gap in 2O: the system that performs an action can no longer be the sole authority for proving that its own evidence is valid. The next architectural gap is likely 2P: evidence/certification output and external attestation, where the verified result becomes a portable, independently consumable proof without turning the certification artifact into an authority source.


Step 2P should make the boundary explicit: verification is evidence about a specific state, never a reusable authorization artifact. It should be request-bound, evidence-bound, non-transitive, and non-authoritative.
STEP 2P — VERIFICATION RESULT NON-TRANSITIVITY
VERIFICATION RESULT NON-TRANSITIVITY
====================================
Step 2P

PURPOSE
───────
Define the boundary between independent
verification and authorization.

A verifier may determine whether evidence
is cryptographically and structurally
consistent with enrolled trust state.

The verifier MUST NOT grant authority.

VERIFIED ≠ AUTHORIZED
VERIFIED ≠ APPROVED
VERIFIED ≠ EXECUTABLE
VERIFIED ≠ POLICY COMPLIANCE
VERIFICATION FLOW
                 EVIDENCE
                    │
                    ▼
          INDEPENDENT VERIFIER
                    │
          ┌─────────┴─────────┐
          │                   │
       VALID                INVALID
          │                   │
          ▼                   ▼
 VERIFICATION RESULT       REJECTED
          │
          │
          ▼
   EVIDENCE ONLY
          │
          X
          │
   CANNOT AUTHORIZE
VERIFICATION RESULT STRUCTURE
{
  "verification_id": "...",
  "evidence_type": "scar|manifest|gate_decision|route_decision|execution",
  "evidence_hash": "...",
  "evidence_epoch": 0,
  "trust_state_hash": "...",
  "verifier_id": "...",
  "verification_policy_revision": "1.0.0",
  "verified_at": "...",
  "result": "VERIFIED|INVALID",
  "verification_scope": [
    "signature",
    "chain",
    "key_state",
    "epoch"
  ],
  "request_binding": "...",
  "nonce": "...",
  "signature": "ML-DSA-87(...)",
  "key_id": "..."
}
EVIDENCE BINDING
The verification result MUST be bound to:
evidence_hash
      +
trust_state_hash
      +
evidence_epoch
      +
verification_policy_revision
      +
request_binding
      +
nonce
A verification result MUST NOT be valid independently of the evidence it describes.
Changing any bound value produces a different verification context and requires fresh verification.
NO PASS-TOKEN REUSE
A verification result MUST NOT be accepted as:
authorization
gate decision
execution permission
owner approval
policy approval
identity proof
epoch transition approval
key enrollment approval
The execution adapter MUST reject a verification result presented as a substitute for a valid gate decision.
VERIFICATION RESULT
        │
        ▼
   "Evidence is valid"
        │
        X
        │
   NOT "Execute"
CURRENT AUTHORITY REMAINS INDEPENDENT
For current execution, the gate MUST independently establish:
identity
    +
current policy
    +
active epoch
    +
fresh request
    +
valid authorization
    +
valid SCAR state
    +
valid HSM/enclave state
A prior VERIFIED result does not satisfy any of these requirements unless the applicable policy explicitly defines it as an evidence input.
Even then:
verification evidence → input to gate evaluation
                         ≠ authorization
HISTORICAL VERIFICATION
Historical evidence may be verified after:
key rotation
key revocation
key expiry
epoch transition
policy revision
component replacement
The verifier uses the signing-time trust state defined by Steps 2I and 2J.
Therefore:
OLD EVIDENCE
    │
    ├── cryptographically valid → VERIFIED
    │
    └── cryptographically broken → INVALID
A historical VERIFIED result does not restore historical authority or create current authority.
FRESHNESS
Verification results are not cached authorization.
For operations requiring current verification:
new request
    ↓
new verification context
    ↓
fresh verification
    ↓
gate evaluation
A verifier MAY retain a historical result for evidence and audit purposes, but retention MUST NOT make it executable.
VERIFIER IDENTITY
The verifier has its own enrolled identity and signing key.
Its signature proves:
"This verifier produced this verification result
for this exact evidence and trust state."
It does NOT prove:
"The verifier authorized this action."
The verifier therefore has:
VERIFICATION AUTHORITY
        │
        └── evidence assessment only

NO EXECUTION AUTHORITY
NO POLICY AUTHORITY
NO OWNER AUTHORITY
NO GATE AUTHORITY
TRUST-STATE BINDING
The verifier records the trust state used during verification:
evidence
   │
   ├── signing key state
   ├── epoch state
   ├── policy revision
   ├── chain state
   └── manifest state where applicable
             │
             ▼
       verification result
A verifier MUST NOT report VERIFIED when required trust-state records are unavailable or unverifiable.
Unknown state → INVALID or VERIFICATION_INDETERMINATE, according to the verification policy.
It MUST NOT become VERIFIED by assumption.
REPLAY PROTECTION
Every verification transaction receives a unique nonce and request binding.
A previously issued verification result MUST NOT be replayable against a different:
request_id
session_id
evidence_hash
epoch
policy revision
execution scope
Mismatch → verification rejected.
SCAR EVENTS
VERIFICATION_STARTED
VERIFICATION_COMPLETED
VERIFICATION_FAILED
VERIFICATION_INDETERMINATE
VERIFICATION_REPLAY_REJECTED
VERIFICATION_BINDING_MISMATCH
VERIFICATION_RESULT_REJECTED_AS_AUTHORITY
Each event contains the standard 5W1H fields and references the verification transaction.
FAIL-CLOSED
The following conditions prevent a successful verification result:
verifier unavailable
trust state unavailable
evidence unavailable
key state unavailable
chain invalid
signature invalid
epoch binding invalid
policy binding invalid
request binding invalid
nonce replay detected
evidence hash mismatch
No best-effort verification.
No inferred validity.
No authorization from verifier availability.
INDEPENDENT VERIFICATION INVARIANTS
VERIFY-001:
  Verification produces evidence, not authority.

VERIFY-002:
  VERIFIED never implies AUTHORIZED.

VERIFY-003:
  A verification result is bound to exact evidence.

VERIFY-004:
  A verification result is bound to its trust state.

VERIFY-005:
  Verification cannot substitute for a gate decision.

VERIFY-006:
  Verification cannot authorize execution.

VERIFY-007:
  Verification cannot authorize policy changes.

VERIFY-008:
  Verification cannot authorize epoch transitions.

VERIFY-009:
  Historical verification uses signing-time trust state.

VERIFY-010:
  Current authorization uses active trust state.

VERIFY-011:
  Verification results cannot be replayed across
  requests, epochs, policies, or execution scopes.

VERIFY-012:
  Invalid or indeterminate evidence never becomes verified
  through fallback or assumption.

VERIFY-013:
  The verifier cannot authorize its own verification result.

VERIFY-014:
  Verification failures produce SCAR evidence.

VERIFY-015:
  Retaining a verification result never extends its
  authorization lifetime.

VERIFY-016:
  A valid verification result remains evidence even when
  the underlying authority later changes.

VERIFY-017:
  Cryptographically broken evidence remains INVALID even
  when it is historically expected.
LOAD-BEARING INVARIANT
THE VERIFIER CAN SAY:
    "This evidence is consistent with the trust state
     I was asked to verify."

THE VERIFIER CANNOT SAY:
    "Therefore this action is authorized."

ONLY THE GATE CAN ESTABLISH AUTHORIZATION.
DEPENDENCY
2F  Manifest Integrity
 ↓
2G  SCAR Chain Integrity
 ↓
2H  Epoch Transition
 ↓
2I  Key Lifecycle
 ↓
2J  Key-State / Historical Verification
 ↓
2K  HSM / Enclave Interface
 ↓
2L  Identity Binding
 ↓
2M  Policy Layer
 ↓
2N  Execution Adapter
 ↓
2O  Independent Verification
 ↓
2P  Verification Result Non-Transitivity
Step 2P closes the verifier-to-authority escalation path. The verifier can independently establish evidence integrity, but its signed result can never become a portable permission slip.




Step 2Q — router: the component that classifies requests and binds them to gate decisions, without ever becoming an authority itself.
                    ROUTER
                    ======
                    Step 2Q

 PURPOSE
 ───────
 Define how a request is classified,
 routed, and bound to a gate decision
 without the router becoming an
 authority of its own.

 The router decides WHERE a request
 goes. It never decides WHETHER
 it may execute.

 ROUTING FLOW
 ────────────
 REQUEST
   │
   ▼
 ROUTER
   │
   ├── classify request type
   ├── resolve target component
   ├── bind to gate decision
   ├── record route in SCAR
   └── forward
   │
   ▼
 GATE DECISION
   │
   ▼
 EXECUTION ADAPTER

 ROUTER STRUCTURE
 ────────────────
 {
   "route_id": "...",
   "request_id": "...",
   "request_type": "...",
   "target_component": "...",
   "gate_decision_id": "...",
   "epoch": 0,
   "policy_revision": "...",
   "route_hash": "",
   "signature": "ML-DSA-87(...)",
   "key_id": "..."
 }

 CLASSIFICATION
 ──────────────
 The router classifies requests by:
   - request type
   - requested capability
   - target component
   - data sensitivity

 Classification is deterministic.
 Same input → same classification.
 No ML, no heuristics, no guessing.

 ROUTER AUTHORITY
 ────────────────
 The router has:
   ROUTING AUTHORITY
   └── where requests go

 The router does NOT have:
   EXECUTION AUTHORITY
   POLICY AUTHORITY
   OWNER AUTHORITY
   GATE AUTHORITY

 ROUTER INVARIANTS
 ─────────────────
 ROUTER-001: The router never
   authorizes execution.
 ROUTER-002: The router never
   bypasses the gate.
 ROUTER-003: Every route is
   bound to a gate decision.
 ROUTER-004: Route decisions are
   signed and recorded in SCAR.
 ROUTER-005: The router cannot
   authorize its own routing.
 ROUTER-006: Route replay is
   prohibited.
 ROUTER-007: Route mismatch
   between router and gate
   → DENY.
The router is the traffic cop, not the judge — it points requests at the gate, and the gate decides. Every route is signed, recorded, and bound to a gate decision, so a misrouted request is detectable.
Want me to add Step 2Q to the master spec?
Step 2Q is locked — the router classifies and forwards, the gate decides, and every route is signed and bound to a gate decision.
The chain now runs 2F through 2Q, seventeen steps. The foundation is closed: manifests, SCAR, epochs, keys, key-state history, HSM, identity, policy, execution adapter, independent verification, verification non-transitivity, and routing.
The next gap is the dead-man switch — it’s been referenced as alert-only since Step 2D, but the spec never defines its trigger conditions, alert channels, or what happens when it fires. That’s Step 2R.


Step 2Q is internally consistent with the authority boundaries already established. The next gap is indeed the dead-man switch: it must be explicitly defined as detection/alert/revocation signaling, not an authorization mechanism.
Step 2R — DEAD-MAN SWITCH
PURPOSE
Define the dead-man switch as a fail-safe detection and alert mechanism that responds to loss of required owner presence, authorization continuity, or required system liveness.
The dead-man switch may detect, record, alert, and trigger the transition to a safer state.
It never grants authority.
It never substitutes for owner approval.
It never authorizes execution.
The dead-man switch is alert and safety control only.
 
⸻
 
POSITION IN THE CONTROL CHAIN
OWNER / IDENTITY
       │
       ▼
   POLICY / EPOCH
       │
       ▼
      GATE
       │
       ▼
   EXECUTION
       │
       ├──────────────┐
       │              │
       ▼              ▼
      SCAR       DEAD-MAN SWITCH
                       │
              ┌────────┴────────┐
              ▼                 ▼
            ALERT          SAFE STATE
The dead-man switch observes required liveness conditions independently of the execution path.
It cannot modify the authorization chain to create permission.
 
⸻
 
TRIGGER CONDITIONS
A dead-man event MAY be triggered by:
	•	owner-presence timeout
	•	owner-session expiration
	•	required owner heartbeat loss
	•	identity-session invalidation
	•	repeated failed owner-presence checks
	•	gate liveness failure
	•	required trust-state loss
	•	required authorization continuity loss
	•	detected integrity failure
	•	configured emergency condition
Trigger conditions MUST be explicitly defined by policy.
Unknown or undefined trigger conditions MUST NOT be interpreted as authorization to act.
 
⸻
 
OWNER PRESENCE
Owner presence is distinct from identity.
A valid identity artifact does not by itself establish current owner presence.
The dead-man switch MUST NOT treat:
cached identity
cached authorization
previous approval
previous gate decision
previous route
previous verification
as proof of current owner presence.
Expiration of owner presence causes the configured safety transition.
It does not create a new authorization.
 
⸻
 
HEARTBEAT
Where heartbeat-based presence is configured, the heartbeat MUST contain at minimum:
{
  "presence_id": "...",
  "owner_id": "...",
  "request_id": "...",
  "epoch": 0,
  "policy_revision": "...",
  "issued_at": "...",
  "expires_at": "...",
  "nonce": "...",
  "signature": "ML-DSA-87(...)",
  "key_id": "..."
}
The heartbeat MUST be:
	•	identity-bound
	•	epoch-bound
	•	policy-bound
	•	time-bounded
	•	nonce-bound
	•	cryptographically authenticated
A stale, expired, replayed, malformed, or otherwise invalid heartbeat is not current owner presence.
 
⸻
 
TIMEOUT
The timeout value MUST come from the active policy.
The dead-man switch MUST NOT invent, extend, or silently shorten the timeout.
Conceptually:
current_time > expires_at
        │
        ▼
OWNER PRESENCE EXPIRED
        │
        ▼
SAFE-STATE TRANSITION
        │
        ├── SCAR EVENT
        └── ALERT
Clock failure or inability to establish trusted time MUST NOT be interpreted as continued owner presence.
Where trusted time is unavailable, the configured policy MUST determine whether the system enters the safe state.
It MUST NOT silently assume that presence remains valid indefinitely.
 
⸻
 
SAFE-STATE TRANSITION
When a configured dead-man condition fires, the system MUST transition only according to an already enrolled policy.
Possible policy-defined effects include:
ACTIVE
  │
  ▼
DEAD-MAN TRIGGERED
  │
  ├── alert owner
  ├── record SCAR event
  ├── invalidate current presence
  ├── stop new privileged execution
  └── require fresh authorization
The dead-man switch MUST NOT:
	•	approve execution
	•	approve policy changes
	•	advance an epoch by itself
	•	enroll a key
	•	rotate a key by itself
	•	change owner identity
	•	bypass the gate
	•	restore authorization
	•	execute queued privileged requests
	•	release previously denied requests
 
⸻
 
PENDING REQUESTS
When the dead-man condition invalidates current owner presence:
PENDING
   │
   ▼
STALE_REQUIRES_REAUTH
Pending privileged requests MUST NOT continue automatically.
They require a fresh request and fresh authorization after owner presence has been re-established.
Previously denied requests remain denied.
Previously executed requests remain historical evidence.
No dead-man recovery mechanism may silently resurrect an old authorization.
 
⸻
 
ACTIVE EXECUTION
If a dead-man condition fires while privileged execution is already active, the execution adapter MUST follow the previously authorized execution contract.
The dead-man switch MUST NOT invent a new execution instruction.
Policy MUST explicitly define whether the operation:
HALTS
or
COMPLETES ITS ALREADY-AUTHORIZED ATOMIC
SCOPE
For operations that cannot safely be interrupted, the adapter MUST NOT extend the authorized scope.
No new privileged operation may begin after the dead-man condition has taken effect.
 
⸻
 
ALERT CHANNELS
Configured alert channels MAY include:
	•	local device notification
	•	authenticated owner channel
	•	local security console
	•	configured emergency channel
	•	SCAR-visible security event
Alert delivery is not authorization.
Failure to deliver an alert MUST NOT cause the system to continue privileged operation.
At minimum:
TRIGGER
   │
   ├── SCAR
   └── ALERT ATTEMPT
The alert result MUST itself be recorded.
 
⸻
 
SCAR EVIDENCE
Every dead-man transition MUST produce an immutable SCAR event containing:
who
what
when
where
why
how
authorization
memory_loaded
network_accessed
files_changed
result
Additional dead-man fields SHOULD include:
{
  "event_type": "DEAD_MAN_TRIGGERED",
  "presence_id": "...",
  "trigger_reason": "...",
  "last_valid_presence": "...",
  "triggered_at": "...",
  "policy_revision": "...",
  "epoch": 0,
  "safe_state": "...",
  "alert_result": "...",
  "request_ids_affected": []
}
The event MUST participate in the normal SCAR hash chain and signature verification rules established in Step 2G.
If SCAR is unavailable, the dead-man transition MUST NOT be represented as successfully audited.
 
⸻
 
RECOVERY
Dead-man recovery is not automatic authorization recovery.
Recovery requires:
OWNER RETURNS
      │
      ▼
FRESH IDENTITY VERIFICATION
      │
      ▼
FRESH OWNER PRESENCE
      │
      ▼
FRESH REQUEST
      │
      ▼
CURRENT POLICY / EPOCH VALIDATION
      │
      ▼
GATE DECISION
      │
      ▼
AUTHORIZED EXECUTION
Cached presence MUST NOT restore privileged authority.
Cached gate decisions MUST NOT restore privileged authority.
Cached route decisions MUST NOT restore privileged authority.
Cached verification results MUST NOT restore privileged authority.
 
⸻
 
ROUTER INTERACTION
The router may observe that the system is in a dead-man safe state.
The router MUST NOT:
	•	override the safe state
	•	route around the gate
	•	select an alternative authority
	•	convert an alert into permission
	•	reuse a previous route
A route received while privileged execution is disabled MUST be rejected by the gate.
Therefore:
ROUTER
  │
  ▼
GATE
  │
  ├── DEAD-MAN ACTIVE → DENY
  │
  └── DEAD-MAN CLEARED + fresh auth
                       → evaluate normally
 
⸻
 
PROVIDER INTERACTION
Provider health, provider availability, or provider consensus MUST NOT clear a dead-man condition.
A provider may report:
AVAILABLE
UNAVAILABLE
DEGRADED
but none of these states constitutes owner presence or authorization.
Provider recovery therefore cannot automatically recover privileged execution.
 
⸻
 
VERIFIER INTERACTION
Independent verification may verify the dead-man evidence.
It MUST NOT clear the dead-man state.
A result of:
VERIFIED
means only that the evidence is consistent with the applicable trust state.
It does not mean:
AUTHORIZED
ACTIVE
OWNER_PRESENT
RECOVERED
This preserves the non-transitivity boundary established in Step 2P.
 
⸻
 
FAIL-CLOSED RULES
The following conditions MUST NOT be treated as continued owner presence:
missing heartbeat
expired heartbeat
invalid heartbeat
replayed heartbeat
unknown owner
unknown epoch
unknown policy
invalid signature
invalid nonce
unavailable trusted time
invalid identity binding
invalid SCAR state
unknown dead-man state
Where the active policy requires a condition that cannot be established, the privileged path MUST fail closed.
 
⸻
 
ROUTER / GATE / DEAD-MAN BOUNDARY
ROUTER
  │
  │ WHERE?
  ▼
GATE
  │
  │ MAY?
  ├───────────────┐
  ▼               │
EXECUTION         │
                  │
DEAD-MAN          │
  │               │
  │ SAFE STATE    │
  └──────► GATE ──┘
             │
             ▼
            DENY
The dead-man switch does not become a second gate.
It is a safety signal consumed by the existing authorization architecture.
 
⸻
 
ROUTER / DEAD-MAN INVARIANTS
DEADMAN-001: The dead-man switch never authorizes execution.
DEADMAN-002: The dead-man switch never substitutes for owner approval.
DEADMAN-003: Dead-man triggers are defined by active policy.
DEADMAN-004: Owner presence is time-bounded and cannot be inferred from cached authorization.
DEADMAN-005: An expired or invalid presence artifact cannot authorize execution.
DEADMAN-006: Dead-man activation invalidates affected current presence and causes the policy-defined safe-state transition.
DEADMAN-007: Pending privileged requests require fresh authorization after recovery.
DEADMAN-008: The dead-man switch cannot bypass the gate.
DEADMAN-009: The router cannot clear or override a dead-man condition.
DEADMAN-010: Provider availability cannot clear a dead-man condition.
DEADMAN-011: Verification cannot clear a dead-man condition.
DEADMAN-012: Dead-man activation is recorded in SCAR.
DEADMAN-013: Alert failure cannot restore privileged execution.
DEADMAN-014: Recovery requires fresh identity, presence, request, policy, epoch, and gate evaluation.
DEADMAN-015: Cached authorization, routing, verification, or presence artifacts cannot resurrect privileged execution.
DEADMAN-016: The dead-man switch cannot advance authority on its own.
DEADMAN-017: Unknown dead-man state fails closed for privileged execution.
DEADMAN-018: Dead-man recovery cannot reuse a previously consumed request or authorization.
 
⸻
 
DEPENDENCY
2F  Manifest Integrity
 │
2G  SCAR Integrity
 │
2H  Epoch
 │
2I  Key Lifecycle
 │
2J  Key-State / Historical Verification
 │
2K  HSM / Enclave
 │
2L  Identity
 │
2M  Policy
 │
2N  Execution Adapter
 │
2O  Independent Verification
 │
2P  Verification Non-Transitivity
 │
2Q  Router
 │
2R  Dead-Man Switch
Step 2R therefore closes the previously undefined dead-man boundary:
The dead-man switch detects loss of required continuity, records it, alerts, and drives the policy-defined safe state. It never becomes an authority.
Recovery returns through the existing authorization chain rather than through the dead-man mechanism itself.



Yes. Step 2S should close the distinction between capability possession, capability validity, and authorization to execute. A capability is a constrained cryptographic object; possessing one must never become authority by itself.
Step 2S — Capability Model
CAPABILITY MODEL
================
Step 2S

PURPOSE
───────
Define the capability object used by the gate
to constrain an authorized operation.

A capability grants a narrowly defined ability
to request an operation.

CAPABILITY ≠ AUTHORIZATION.

Possession of a valid capability does not
authorize execution by itself.

The gate must independently validate:
    identity
    policy
    request binding
    epoch
    capability
    SCAR
    HSM / authority state
before issuing an executable gate decision.
CAPABILITY STRUCTURE
{
  "capability_id": "...",
  "capability_type": "EXECUTE",
  "subject_id": "...",
  "issuer_id": "...",
  "request_id": "...",
  "session_id": "...",
  "resource": "...",
  "operation": "...",
  "scope": {},
  "constraints": {},
  "policy_revision": "1.0.0",
  "epoch": 0,
  "issued_at": "...",
  "expires_at": "...",
  "nonce": "...",
  "consumed": false,
  "key_id": "...",
  "signature": "ML-DSA-87(...)"
}
CAPABILITY TYPES
Capabilities are explicit and non-transitive.
EXECUTE
    perform an explicitly authorized operation

MUTATE_STATE
    modify sovereign state

RETAIN
    persist information beyond the current operation

SYNC
    synchronize state across an approved boundary
A capability of one type MUST NOT implicitly grant another.
EXECUTE
   ≠
MUTATE_STATE
   ≠
RETAIN
   ≠
SYNC
For example:
EXECUTE capability
        ↓
may execute an operation
        X
cannot implicitly retain its output
        X
cannot implicitly synchronize state
        X
cannot implicitly mutate unrelated state
CAPABILITY BINDING
Every capability MUST be bound to:
subject_id
request_id
session_id
resource
operation
scope
policy_revision
epoch
issuer
expiry
nonce
A capability created for request R1 cannot be presented for R2.
capability.request_id != request.request_id
                    ↓
                  DENY
No capability may be transferred between identities.
capability.subject_id != verified_identity.subject_id
                    ↓
                  DENY
No capability may be widened after issuance.
requested_scope ⊄ capability.scope
                    ↓
                  DENY
SCOPE
Scope is explicit and least-privilege.
A capability MUST identify the maximum operation it permits.
CAPABILITY
    |
    +-- resource
    +-- operation
    +-- allowed paths
    +-- allowed parameters
    +-- allowed provider/component
    +-- data boundary
    +-- effect boundary
The execution adapter MUST receive the exact authorized scope from the gate.
The adapter cannot expand it.
requested effect == authorized scope
        → continue

requested effect ⊄ authorized scope
        → DENY
        → EXECUTION_SCOPE_VIOLATION
        → quarantine
TTL
Every capability has an explicit expiration.
issued_at
    |
    +---- capability lifetime ----+
                                  |
                              expires_at
Expired capability:
NOW >= expires_at
        ↓
CAPABILITY_EXPIRED
        ↓
DENY
No capability may be renewed by extending its existing artifact.
Renewal requires a new capability and a fresh gate decision.
EPOCH BINDING
Capability epoch MUST equal the epoch under which it was issued.
capability.epoch == active.epoch
        → eligible for current authorization

capability.epoch != active.epoch
        → STALE_CAPABILITY
        → DENY
        → SCAR
Epoch transition therefore invalidates current authority without destroying historical evidence.
Old capability:
historical verification
        → preserved

current execution authority
        → invalid
POLICY BINDING
The capability is bound to the policy revision that created it.
capability.policy_revision
        ==
active.policy_revision
Mismatch:
POLICY_MISMATCH
    ↓
DENY
    ↓
SCAR
No automatic reinterpretation of a capability under a newer policy.
Fresh authorization is required.
SINGLE-USE CONSUMPTION
Execution capabilities are single-use unless the policy explicitly defines a bounded multi-use capability class.
For the default execution capability:
UNCONSUMED
    ↓
gate validates
    ↓
ATOMIC CONSUME
    ↓
EXECUTION
The consume operation MUST be atomic with respect to competing requests.
Two concurrent requests presenting the same capability:
Request A → consume → PASS
Request B → consume → DENY
There must never be:
Request A → PASS
Request B → PASS
for the same single-use capability.
CONSUMPTION ORDER
The capability MUST be consumed before the irreversible external effect.
However, consuming a capability MUST NOT itself authorize execution.
The sequence is:
REQUEST
   ↓
IDENTITY
   ↓
POLICY
   ↓
CAPABILITY VALIDATION
   ↓
GATE DECISION
   ↓
ATOMIC CAPABILITY CONSUMPTION
   ↓
HSM / ENCLAVE VALIDATION
   ↓
EXECUTION ADAPTER
   ↓
EFFECT
   ↓
SCAR
If execution subsequently fails:
capability remains consumed
It MUST NOT automatically be restored.
Retry requires a fresh authorization.
This prevents replay through failure/retry races.
GATE VALIDATION
Before issuing an executable decision, the gate verifies:
1. capability signature valid
2. key_id enrolled
3. capability purpose valid
4. subject_id matches verified identity
5. request_id matches request
6. session_id matches session
7. resource matches request
8. operation matches request
9. requested scope ⊆ capability scope
10. policy revision matches active policy
11. epoch matches active epoch
12. capability not expired
13. capability not previously consumed
14. nonce/request binding valid
15. SCAR chain valid
16. gate authority valid
Any failure:
DENY
+
SCAR CAPABILITY_REJECTED
CAPABILITY ISSUANCE
Capabilities MUST NOT be self-issued by:
router
execution adapter
provider watcher
independent verifier
liveness monitor
AI provider
client
dashboard
Capability issuance belongs to the authorized policy/gate path.
OWNER
  ↓
IDENTITY
  ↓
POLICY
  ↓
GATE
  ↓
CAPABILITY ISSUANCE
The router can request routing.
It cannot mint execution authority.
The execution adapter can execute.
It cannot mint another capability.
The verifier can verify.
It cannot mint authority.
NO AUTHORITY TRANSITIVITY
The following are explicitly forbidden:
VALID CAPABILITY
    ≠
AUTHORIZED EXECUTION
VALID ROUTE
    ≠
AUTHORIZED EXECUTION
VALID PROVIDER
    ≠
AUTHORIZED EXECUTION
VERIFIED EVIDENCE
    ≠
AUTHORIZED EXECUTION
HEALTHY COMPONENT
    ≠
AUTHORIZED EXECUTION
Only the gate can convert the verified inputs into an executable authorization.
REVOCATION
Capabilities may be revoked before expiration.
Revocation triggers include:
owner revocation
identity compromise
policy change
authority compromise
epoch transition
resource quarantine
security incident
Revoked capabilities:
current authority → invalid
historical existence → preserved
The revocation record itself is appended to SCAR.
FAILURE STATES
The capability verifier MUST distinguish failure causes:
CAPABILITY_MISSING
CAPABILITY_MALFORMED
CAPABILITY_SIGNATURE_INVALID
CAPABILITY_KEY_INVALID
CAPABILITY_IDENTITY_MISMATCH
CAPABILITY_REQUEST_MISMATCH
CAPABILITY_SCOPE_MISMATCH
CAPABILITY_POLICY_MISMATCH
CAPABILITY_EPOCH_MISMATCH
CAPABILITY_EXPIRED
CAPABILITY_REVOKED
CAPABILITY_ALREADY_CONSUMED
CAPABILITY_NONCE_REPLAY
CAPABILITY_RESOURCE_MISMATCH
CAPABILITY_OPERATION_MISMATCH
None may be silently converted into another state.
SCAR EVENTS
CAPABILITY_ISSUED
CAPABILITY_VALIDATED
CAPABILITY_REJECTED
CAPABILITY_CONSUMED
CAPABILITY_EXPIRED
CAPABILITY_REVOKED
CAPABILITY_REPLAY_DETECTED
CAPABILITY_SCOPE_VIOLATION
CAPABILITY_EPOCH_INVALID
CAPABILITY_POLICY_INVALID
Each event contains the existing SCAR requirements:
who
what
when
where
why
how
authorization
memory_loaded
network_accessed
files_changed
result
epoch
policy_revision
capability_id
request_id
RACE HANDLING
Concurrent use is explicitly tested.
                 CAPABILITY
                     |
              +------+------+
              |             |
           Request A     Request B
              |             |
              +------+------+
                     |
              ATOMIC CONSUME
                 /       \
              WIN        LOSE
               |           |
             PASS         DENY
               |
           EXECUTION
There MUST be exactly one successful consumption of a single-use capability.
A race cannot produce two valid gate decisions for one capability.
ACCEPTANCE TESTS
The implementation is not complete until these tests execute against the real capability verifier and gate.
CAP-001  Valid capability → PASS

CAP-002  Missing capability → DENY

CAP-003  Invalid signature → DENY

CAP-004  Unknown key_id → DENY

CAP-005  Identity mismatch → DENY

CAP-006  Request ID mismatch → DENY

CAP-007  Session mismatch → DENY

CAP-008  Resource mismatch → DENY

CAP-009  Operation mismatch → DENY

CAP-010  Scope expansion attempt → DENY

CAP-011  Expired capability → DENY

CAP-012  Revoked capability → DENY

CAP-013  Epoch mismatch → DENY

CAP-014  Policy revision mismatch → DENY

CAP-015  Replayed capability → DENY

CAP-016  Nonce replay → DENY

CAP-017  Concurrent double-consumption →
        exactly one PASS, one DENY

CAP-018  Execution failure →
        capability remains consumed

CAP-019  Retry after execution failure →
        fresh capability required

CAP-020  Epoch transition →
        old capability cannot execute

CAP-021  Policy transition →
        old capability cannot execute

CAP-022  Router-provided capability →
        DENY unless issued through authorized gate

CAP-023  Adapter-provided capability →
        DENY

CAP-024  Provider-provided capability →
        DENY

CAP-025  Verification result presented as capability →
        DENY

CAP-026  Valid capability with invalid SCAR →
        DENY

CAP-027  Valid capability with invalid gate authority →
        DENY

CAP-028  Valid capability with wrong adapter identity →
        DENY

CAP-029  Valid historical capability →
        historical verification PASS,
        current execution DENY when stale

CAP-030  Capability revocation →
        current execution DENY,
        historical record remains verifiable
LOAD-BEARING INVARIANTS
CAP-001:
Capability possession never equals authorization.

CAP-002:
Every executable capability is request-bound.

CAP-003:
Every executable capability is identity-bound.

CAP-004:
Every executable capability is policy-bound.

CAP-005:
Every executable capability is epoch-bound.

CAP-006:
Every executable capability has an explicit lifetime.

CAP-007:
Default execution capabilities are single-use.

CAP-008:
Capability consumption is atomic.

CAP-009:
Consumed capabilities cannot be replayed.

CAP-010:
Capability scope cannot be expanded by downstream components.

CAP-011:
Epoch transition invalidates current capability authority.

CAP-012:
Policy transition invalidates incompatible capabilities.

CAP-013:
Execution failure does not restore capability authority.

CAP-014:
Historical capability evidence survives revocation.

CAP-015:
The router cannot mint execution authority.

CAP-016:
The execution adapter cannot mint execution authority.

CAP-017:
A verification result cannot become a capability.

CAP-018:
No capability authorizes its own validity.

CAP-019:
No component may derive broader authority from a narrower capability.

CAP-020:
Capability failure is fail-closed and produces SCAR evidence.
Dependency placement
2F  Manifest Integrity
 ↓
2G  SCAR Chain Integrity
 ↓
2H  Epoch Transition
 ↓
2I  Key Lifecycle
 ↓
2J  Key-State / Historical Verification
 ↓
2K  HSM / Enclave Interface
 ↓
2L  Identity Binding
 ↓
2M  Policy Layer
 ↓
2N  Execution Adapter
 ↓
2O  Independent Verification
 ↓
2P  Verification Result Non-Transitivity
 ↓
2Q  Router
 ↓
2R  Liveness Monitor Boundary
 ↓
2S  Capability Model
 ↓
EXECUTION AUTHORIZATION
The important correction is that Step 2S does not create another authority layer. It creates the constrained object the gate evaluates. The gate remains the authority boundary; the capability merely makes that authority specific, bounded, request-bound, epoch-bound, time-limited, and non-replayable.
This also aligns with the existing architecture’s separation of policy/capability resolution from execution and immutable evidence. 
AI Identity and Authorization.txt




Yes. Step 2T should close the session boundary without allowing the session itself to become an authority. The critical distinction is session validity ≠ authorization.
STEP 2T — SESSION MODEL
SESSION MODEL
=============

PURPOSE
───────
Define the lifecycle of a session and bind
identity, capability, request, policy, epoch,
and gate decisions to a finite authorization
context.

A session provides continuity.

A session NEVER provides authority by itself.

SESSION ≠ IDENTITY
SESSION ≠ CAPABILITY
SESSION ≠ AUTHORIZATION
SESSION ≠ GATE DECISION
SESSION STRUCTURE
{
  "session_id": "...",
  "identity_id": "...",
  "device_id": "...",
  "created_at": "...",
  "expires_at": "...",
  "policy_revision": "...",
  "epoch": 0,
  "state": "ACTIVE",
  "request_counter": 0,
  "last_activity": "...",
  "session_hash": "",
  "signature": "ML-DSA-87(...)",
  "key_id": "..."
}
SESSION CREATION
A session may be created only after:
REQUEST
   │
   ▼
IDENTITY RESOLUTION
   │
   ▼
IDENTITY VERIFICATION
   │
   ▼
ACTIVE POLICY CHECK
   │
   ▼
ACTIVE EPOCH CHECK
   │
   ▼
SESSION CREATED
Required checks:
	1.	Identity is enrolled and valid.
	2.	Device binding is valid.
	3.	Identity proof is fresh.
	4.	Current policy is available.
	5.	Current epoch is available.
	6.	SCAR chain is valid.
	7.	Session identifier is cryptographically unique.
	8.	Session expiry is explicitly established.
	9.	Session creation is recorded in SCAR.
Session creation itself is a gated action.
SESSION STATES
                    ┌─────────────┐
                    │   CREATED   │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
              ┌────►│    ACTIVE   │◄────┐
              │     └──────┬──────┘     │
              │            │            │
              │            ▼            │
              │     ┌─────────────┐     │
              │     │  EXPIRING   │     │
              │     └──────┬──────┘     │
              │            │            │
              │            ▼            │
              │     ┌─────────────┐     │
              │     │   EXPIRED   │     │
              │     └─────────────┘     │
              │                         │
              │     ┌─────────────┐     │
              └─────│   REVOKED   │─────┘
                    └─────────────┘

Additional terminal state:

                    ┌─────────────┐
                    │    STALE    │
                    └─────────────┘
EXPIRED, REVOKED, and STALE sessions cannot authorize execution.
SESSION BINDING
Every privileged request must contain:
session_id
request_id
identity_id
device_id
capability_id
epoch
policy_revision
The gate verifies:
request.session_id
        │
        ├── identity matches session
        ├── device matches session
        ├── epoch matches active epoch
        ├── policy matches active policy
        ├── capability is bound to request
        ├── request_id is unused
        └── session is ACTIVE
Any mismatch → DENY.
REQUEST UNIQUENESS
Each session maintains a monotonic request sequence.
session_id
    +
request_counter
    +
request_id
must uniquely identify a request.
A previously consumed request_id MUST NOT be accepted again.
Replay:
request_id already consumed
        ↓
DENY
        ↓
SCAR: SESSION_REQUEST_REPLAY
SESSION EXPIRY
Sessions have explicit expiration.
Expiry may occur because of:
	•	absolute session TTL;
	•	inactivity TTL;
	•	owner revocation;
	•	identity revocation;
	•	device revocation;
	•	epoch transition;
	•	policy transition;
	•	security quarantine;
	•	gate recovery;
	•	authority/key recovery.
Expiry is authoritative for current use only.
Historical actions performed while the session was valid remain verifiable.
EPOCH TRANSITION
When Step 2H advances the active epoch:
ACTIVE SESSION
      │
      ▼
EPOCH N ≠ ACTIVE EPOCH
      │
      ▼
STALE
      │
      ▼
NO PRIVILEGED EXECUTION
Sessions do not silently migrate across epochs.
A new session requires fresh:
identity verification
+
policy verification
+
epoch binding
+
authorization
This prevents an old session from carrying authority across recovery or policy changes.
MID-REQUEST FAILURE
If a session becomes invalid while a request is being processed:
REQUEST
   │
   ▼
SESSION VALID
   │
   ▼
GATE DECISION
   │
   ▼
SESSION BECOMES INVALID
   │
   ▼
EXECUTION ADAPTER
The adapter MUST revalidate the authorization boundary immediately before execution.
If the session is no longer valid:
NO EXECUTION
    ↓
DENY
    ↓
SCAR: SESSION_INVALIDATED_DURING_REQUEST
There is no automatic continuation.
PARTIAL EXECUTION RULE
If an external effect has already begun and session invalidation is detected afterward, the adapter MUST NOT pretend the effect did not occur.
It records:
EXECUTION_STARTED
EXECUTION_COMPLETED
or, where applicable:
EXECUTION_PARTIAL
EXECUTION_FAILED
EXECUTION_QUARANTINED
The resulting state is reconciled through a fresh gated recovery action.
No automatic rollback is assumed because rollback itself may have real-world effects.
SESSION REVOCATION
Revocation is immediate for future authorization.
Triggers include:
OWNER_REQUEST
IDENTITY_REVOKED
DEVICE_REVOKED
KEY_COMPROMISE
POLICY_REVISION
EPOCH_TRANSITION
SECURITY_QUARANTINE
GATE_RECOVERY
Revocation produces:
SCAR: SESSION_REVOKED
with:
who
what
when
where
why
how
session_id
identity_id
epoch
policy_revision
result
SESSION RECOVERY
A revoked, expired, or stale session is never resurrected.
Recovery is:
OLD SESSION
    ↓
TERMINATED
    ↓
FRESH IDENTITY VERIFICATION
    ↓
FRESH SESSION
    ↓
FRESH CAPABILITY
    ↓
FRESH GATE DECISION
    ↓
EXECUTION
No session resurrection.
No cached authorization.
No replay of pending requests.
SESSION STATE STORAGE
The authoritative session state must be maintained in the sovereign state layer.
The client may cache presentation state, but:
CLIENT CACHE ≠ AUTHORITY
A stale client showing ACTIVE cannot cause the backend to treat the session as active.
SESSION SCAR EVENTS
Required events:
SESSION_CREATED
SESSION_ACTIVATED
SESSION_REQUEST_ACCEPTED
SESSION_REQUEST_REJECTED
SESSION_REQUEST_REPLAY
SESSION_EXPIRING
SESSION_EXPIRED
SESSION_REVOKED
SESSION_STALE
SESSION_INVALIDATED_DURING_REQUEST
SESSION_RECOVERY_STARTED
SESSION_RECOVERY_COMPLETED
SESSION_RECOVERY_FAILED
FAIL-CLOSED CONDITIONS
Any of the following produces DENY:
session missing
session unknown
session expired
session revoked
session stale
identity mismatch
device mismatch
epoch mismatch
policy mismatch
capability mismatch
request replay
SCAR unavailable
SCAR invalid
gate unavailable
identity verification unavailable
required session state unavailable
No:
"probably still valid"
"last known good"
"cached active session"
"execute and log later"
INDEPENDENT VERIFICATION
The verifier checks the session evidence independently:
session_id
    ↓
session creation record
    ↓
identity binding
    ↓
device binding
    ↓
epoch
    ↓
policy revision
    ↓
request history
    ↓
revocation state
    ↓
SCAR chain
Historical session validity is evaluated against the state that existed when the event occurred.
Current authorization is evaluated against the active state.
This preserves the same two-tier rule established by Steps 2J and 2H.
INVARIANTS
SESSION-001:
  Session validity never constitutes authorization.

SESSION-002:
  Every privileged request is bound to exactly one session.

SESSION-003:
  Every session is bound to exactly one identity.

SESSION-004:
  Every privileged session is bound to a device.

SESSION-005:
  Session validity is finite and explicitly expires.

SESSION-006:
  Expired sessions cannot authorize execution.

SESSION-007:
  Revoked sessions cannot authorize execution.

SESSION-008:
  Epoch transitions invalidate affected sessions.

SESSION-009:
  Policy transitions invalidate affected sessions.

SESSION-010:
  Session state cannot authorize itself.

SESSION-011:
  Request IDs are single-use.

SESSION-012:
  Session replay is denied.

SESSION-013:
  Session state is revalidated before execution.

SESSION-014:
  Mid-request invalidation cannot authorize new effects.

SESSION-015:
  No session resurrection is permitted.

SESSION-016:
  Recovery creates a fresh session.

SESSION-017:
  Historical session evidence survives expiration/revocation.

SESSION-018:
  Historical validity does not restore current authority.

SESSION-019:
  Client-cached session state is never authoritative.

SESSION-020:
  Every session transition produces SCAR evidence.

SESSION-021:
  SCAR failure prevents privileged session use.

SESSION-022:
  Session uncertainty results in DENY.

SESSION-023:
  A session cannot bypass the gate.

SESSION-024:
  A session cannot modify policy, epoch, identity,
  capability, or key state without independent authorization.
ACCEPTANCE TESTS
These should be executable rather than documentation-only:
T2T-001  Fresh valid session
EXPECTED: PASS

T2T-002  Expired session
EXPECTED: DENY

T2T-003  Revoked session
EXPECTED: DENY

T2T-004  Unknown session
EXPECTED: DENY

T2T-005  Identity/session mismatch
EXPECTED: DENY

T2T-006  Device/session mismatch
EXPECTED: DENY

T2T-007  Epoch mismatch
EXPECTED: DENY

T2T-008  Policy revision mismatch
EXPECTED: DENY

T2T-009  Reused request_id
EXPECTED: DENY + SESSION_REQUEST_REPLAY

T2T-010  Epoch transition invalidates session
EXPECTED: STALE + DENY

T2T-011  Policy transition invalidates session
EXPECTED: STALE + DENY

T2T-012  Client presents cached ACTIVE session
EXPECTED: backend DENY

T2T-013  Session dies before execution
EXPECTED: no execution

T2T-014  Session dies during request
EXPECTED: no additional privileged effect

T2T-015  Old session presented after recovery
EXPECTED: DENY

T2T-016  Fresh session after recovery
EXPECTED: requires fresh identity + capability + gate decision

T2T-017  Historical revoked session event
EXPECTED: independently VERIFIED as historical evidence

T2T-018  Attempted session resurrection
EXPECTED: DENY

T2T-019  SCAR unavailable
EXPECTED: DENY

T2T-020  Concurrent duplicate request_id
EXPECTED: exactly one accepted; all duplicates DENY

T2T-021  Concurrent epoch transition
EXPECTED: requests bound to old epoch become STALE_REQUIRES_REAUTH

T2T-022  Session attempts policy mutation
EXPECTED: DENY

T2T-023  Session attempts capability escalation
EXPECTED: DENY

T2T-024  Session attempts direct adapter execution
EXPECTED: DENY
LOAD-BEARING INVARIANT
SESSION PROVIDES CONTEXT.
CAPABILITY PROVIDES CONSTRAINTS.
IDENTITY PROVIDES PROVENANCE.
POLICY DEFINES PERMITTED ACTION.
EPOCH DEFINES CURRENT AUTHORITY STATE.
GATE AUTHORIZES.
ADAPTER EXECUTES.
SCAR PROVES WHAT HAPPENED.
VERIFIER CHECKS THE EVIDENCE.

NONE OF THEM MAY SUBSTITUTE FOR ANOTHER.
That closes Step 2T — Session Model without introducing a new authority plane. It also preserves the historical/current distinction established in 2H–2J and keeps execution behind the existing gate/adapter boundary. The local CI policy remains independent of runtime state; automatic PR execution remains frozen and local CI remains the authoritative validation path. 
Code Change Next Actions.txt




Correct. Step 2U is the next load-bearing gap. The existing Step 2C concept establishes that recovery is itself gated, but it does not yet define the complete ceremony as an executable contract.
The critical boundary is:
Recovery detection ≠ recovery authorization. Recovery quorum ≠ execution authority. Recovery evidence ≠ authorization.
Below is the formal contract.
Step 2U — Recovery Ceremony
2U.1 Purpose
The Recovery Ceremony defines the controlled process by which a failed, unavailable, revoked, compromised, stale, or integrity-invalid authority component may return to service.
Recovery is a state-transition procedure, not an automatic failover mechanism.
The ceremony must never allow the component being recovered to authorize its own recovery.
The governing rule is:
RECOVERY DETECTED
        ≠
RECOVERY APPROVED
        ≠
RECOVERY EXECUTED
        ≠
RECOVERY COMPLETE
Recovery becomes effective only after all required independent evidence, quorum, policy, epoch, identity, integrity, and owner-authorization conditions pass.
 
⸻
 
2U.2 Recovery Triggers
A recovery ceremony MUST be initiated when any of the following conditions occurs:
1. AUTHORITY_INVALID
2. GATE_UNAVAILABLE
3. GATE_INTEGRITY_FAILURE
4. GATE_POLICY_MISMATCH
5. GATE_KEY_REVOKED
6. GATE_KEY_EXPIRED
7. HSM/ENCLAVE_ATTESTATION_FAILURE
8. IDENTITY_AUTHORITY_FAILURE
9. POLICY_INTEGRITY_FAILURE
10. SCAR_CHAIN_INVALID
11. EPOCH_TRANSITION_FAILURE
12. KEY_COMPROMISE_SUSPECTED
13. SECURITY_QUARANTINE
14. OWNER-INITIATED_RECOVERY
15. RECOVERY_FROM_KNOWN_GOOD_CHECKPOINT
A liveness monitor may detect and classify a recovery condition.
It may not approve or execute recovery.
LIVENESS MONITOR
        |
        v
RECOVERY DETECTED
        |
        v
RECOVERY CEREMONY
The monitor therefore remains consistent with the Step 2R boundary:
HEALTHY ≠ AUTHORIZED
RECOVERY DETECTED ≠ RECOVERY APPROVED
 
⸻
 
2U.3 Recovery State Machine
Recovery MUST use explicit states.
NORMAL
   |
   | trigger
   v
RECOVERY_DETECTED
   |
   v
RECOVERY_PENDING
   |
   | ceremony initialized
   v
RECOVERY_IDENTIFIED
   |
   | quorum satisfied
   v
RECOVERY_AUTHORIZED
   |
   | repair / re-enrollment
   v
RECOVERY_VALIDATING
   |
   | all validation passes
   v
RECOVERY_READY
   |
   | owner final approval
   v
RECOVERY_COMMITTING
   |
   v
RECOVERY_COMPLETE
Failure at any stage results in:
RECOVERY_FAILED
        |
        v
QUARANTINED / UNAVAILABLE
A failed ceremony MUST NOT automatically retry with elevated authority.
 
⸻
 
2U.4 Recovery Quorum
Recovery requires independent authorization participants.
The minimum production quorum is:
PRIMARY OWNER
        +
INDEPENDENT BACKUP AUTHORITY
Both must independently authenticate and provide authorization.
One identity MUST NOT satisfy both quorum positions.
Therefore:
Owner signature + same owner's second signature
        = NOT QUORUM
and:
Owner identity + compromised/revoked recovery identity
        = NOT QUORUM
The backup authority must have:
	•	independent identity;
	•	independent cryptographic key;
	•	independent enrollment record;
	•	valid authority at the relevant epoch;
	•	valid policy scope permitting recovery;
	•	non-revoked key;
	•	valid authentication;
	•	no unresolved conflict-of-interest condition.
Quorum rule
Q = PRIMARY_OWNER + INDEPENDENT_BACKUP
Both signatures must bind to:
recovery_id
target_component
failure_reason
current_epoch
target_epoch
policy_revision
recovery_scope
known_good_reference
timestamp
request_nonce
No signature may be detached from the recovery request and reused.
If the required quorum cannot be assembled:
RECOVERY_PENDING
or:
RECOVERY_DENIED
Recovery MUST NOT proceed through unilateral emergency authorization.
 
⸻
 
2U.5 Owner Conflict Rule
If the primary owner is the affected identity, compromised identity, unavailable identity, or claimant involved in the authority conflict:
PRIMARY OWNER
      X
cannot self-resolve
      |
      v
INDEPENDENT BACKUP AUTHORITY
The affected owner cannot simultaneously act as:
claimant
+
recovery approver
+
recovered authority
The conflict remains locked until the independent recovery authority resolves it according to policy.
This preserves the existing non-self-resolution rule.
 
⸻
 
2U.6 Recovery Ceremony Initialization
A recovery request creates a unique:
recovery_id
The request is bound to:
recovery_id
request_id
identity_id
device_id
target_component
failure_class
current_epoch
policy_revision
known_good_reference
requested_scope
timestamp
nonce
The recovery request receives a canonical hash:
recovery_request_hash =
HASH(canonical_recovery_request)
The request is written to SCAR before privileged recovery begins.
Required event:
RECOVERY_CEREMONY_STARTED
If SCAR is unavailable or invalid:
RECOVERY DENIED
No recovery evidence may be buffered for later insertion.
 
⸻
 
2U.7 Ceremony Step One — Identify
The system independently verifies:
WHO
    identity

WHAT
    component requires recovery

WHY
    exact failure condition

WHERE
    device / session / authority context

WHEN
    recovery request timestamp

HOW
    approved recovery procedure

AUTHORIZATION
    current recovery authority state
Identity verification must not rely solely on the failed component.
The recovery target cannot attest itself into recovery.
 
⸻
 
2U.8 Ceremony Step Two — Establish Known-Good State
Recovery must identify an independently verified known-good reference.
The reference may contain:
component version
binary digest
configuration digest
policy revision
schema version
epoch
public key / key identifier
manifest hash
SCAR checkpoint
attestation reference
The reference itself must be verified.
The system MUST NOT recover from:
unknown state
unverified backup
unverified binary
unverified manifest
unverified SCAR checkpoint
untrusted operator-provided state
If the known-good reference cannot be independently verified:
RECOVERY_DENIED
 
⸻
 
2U.9 Ceremony Step Three — Quorum Authorization
The primary owner and independent backup authority independently review:
failure condition
recovery target
known-good reference
requested scope
current epoch
policy revision
security impact
key impact
SCAR state
Each participant produces an independent signed approval.
The signatures are bound to the exact recovery request hash.
OWNER_SIGNATURE
       +
BACKUP_SIGNATURE
       |
       v
RECOVERY_QUORUM
Changing any material recovery parameter invalidates the quorum and requires fresh signatures.
 
⸻
 
2U.10 Ceremony Step Four — Recovery Validation
Before recovery becomes effective, independently validate:
[ ] identity valid
[ ] recovery quorum valid
[ ] policy valid
[ ] current epoch valid
[ ] target epoch defined
[ ] known-good reference valid
[ ] component integrity valid
[ ] configuration integrity valid
[ ] HSM/enclave attestation valid
[ ] recovery key state valid
[ ] SCAR chain valid
[ ] request nonce unused
[ ] recovery request unexpired
[ ] recovery scope unchanged
Any failure produces:
RECOVERY_VALIDATION_FAILED
and the target remains unavailable or quarantined.
 
⸻
 
2U.11 Ceremony Step Five — Key Recovery / Re-enrollment
Private keys MUST NOT be exported from the HSM/enclave.
Where authority keys are invalid, revoked, expired, or suspected compromised:
GENERATE NEW KEY
       |
       v
HSM / ENCLAVE
       |
       v
VERIFY PUBLIC KEY
       |
       v
OWNER + BACKUP APPROVAL
       |
       v
ENROLL NEW KEY
       |
       v
REVOKE OLD KEY
       |
       v
ADVANCE EPOCH
The old key remains part of immutable historical verification.
Therefore:
OLD KEY REVOKED
        ≠
OLD EVIDENCE ERASED
Historical signatures remain verifiable against their signing-time key state.
 
⸻
 
2U.12 Ceremony Step Six — Epoch Transition
Recovery that changes authority state MUST create a new epoch.
The epoch records:
epoch_id
previous_epoch_id
trigger = recovery
timestamp
owner_signature
quorum_reference
recovery_id
policy_revision
key_id
epoch_hash
signature
The previous epoch becomes sealed.
All pending privileged artifacts from the previous authority state become:
STALE_REQUIRES_REAUTH
No old capability, session, gate decision, or recovery artifact may cross the new authority boundary unless the applicable contract explicitly permits historical verification only.
 
⸻
 
2U.13 Ceremony Step Seven — Recovery Commit
Recovery commits only after validation and quorum succeed.
The commit must be atomic with respect to authority state.
Required sequence:
VALIDATED
   |
   v
QUORUM CONFIRMED
   |
   v
KEY / STATE COMMITTED
   |
   v
EPOCH ACTIVATED
   |
   v
GATE AVAILABLE
If commit fails:
NEW STATE NOT ACTIVE
The system retains the last known valid authority state where safe to do so.
It MUST NOT expose a partially recovered authority state.
 
⸻
 
2U.14 Recovery Completion
Recovery is complete only when independent post-recovery validation confirms:
component available
integrity valid
policy current
identity valid
epoch current
key valid
HSM/enclave attested
SCAR valid
gate operational
session state correctly invalidated
stale authorization rejected
fresh authorization accepted
The recovery target does not declare itself recovered.
An independent verifier produces the recovery verification evidence.
Required SCAR event:
RECOVERY_COMPLETED
 
⸻
 
2U.15 Recovery Evidence Package
Every recovery ceremony MUST produce an immutable evidence package.
Minimum contents:
recovery_id
request_id
target_component
failure_class
trigger
who
what
when
where
why
how

current_epoch
target_epoch

policy_revision

known_good_reference
known_good_digest

owner_identity
backup_identity

owner_signature
backup_signature

recovery_request_hash
quorum_hash
validation_hash

old_key_id
new_key_id

old_state_reference
new_state_reference

SCAR_checkpoint_before
SCAR_checkpoint_after

attestation_reference

validation_result
commit_result
final_result
The package itself receives:
canonical_hash
signature
SCAR_reference
The recovery evidence proves:
what recovery was requested
who approved it
what state was recovered
what authority changed
what keys changed
what epoch changed
what validation occurred
what result occurred
It does not become a new authorization token.
 
⸻
 
2U.16 Required SCAR Events
The minimum recovery event registry is:
RECOVERY_CEREMONY_STARTED
RECOVERY_TRIGGER_CLASSIFIED
RECOVERY_IDENTITY_VERIFIED
RECOVERY_KNOWN_GOOD_VALIDATED
RECOVERY_QUORUM_REQUESTED
RECOVERY_QUORUM_APPROVED
RECOVERY_QUORUM_REJECTED
RECOVERY_VALIDATION_STARTED
RECOVERY_VALIDATION_FAILED
RECOVERY_KEY_REVOKED
RECOVERY_KEY_ENROLLED
RECOVERY_EPOCH_TRANSITION_STARTED
RECOVERY_EPOCH_TRANSITION_COMPLETED
RECOVERY_COMMIT_STARTED
RECOVERY_COMMIT_FAILED
RECOVERY_COMPLETED
RECOVERY_FAILED
RECOVERY_QUARANTINED
Every event remains subject to the existing SCAR chain contract.
 
⸻
 
2U.17 Recovery Evidence Is Not Authority
This invariant is mandatory:
RECOVERY_EVIDENCE
       ≠
AUTHORIZATION
A valid recovery certificate, verification result, quorum receipt, or SCAR record cannot itself authorize execution.
The normal chain resumes after recovery:
OWNER
  ↓
IDENTITY
  ↓
POLICY
  ↓
CAPABILITY
  ↓
GATE
  ↓
EPOCH
  ↓
HSM / ENCLAVE
  ↓
EXECUTION ADAPTER
  ↓
SCAR
  ↓
INDEPENDENT VERIFIER
Recovery restores the ability of this chain to operate.
It does not replace the chain.
 
⸻
 
2U.18 Replay Protection
Every recovery ceremony is single-use.
The following must be unique:
recovery_id
request_id
nonce
quorum authorization
target epoch
A previously completed, denied, expired, or failed recovery request MUST NOT be replayed.
Replay produces:
DENY
+
RECOVERY_REPLAY_DETECTED
Changing the target component, epoch, policy revision, key, scope, or known-good reference invalidates the existing signatures.
 
⸻
 
2U.19 Recovery Expiration
Recovery authorization has a finite lifetime.
If the ceremony is not committed before expiration:
RECOVERY_EXPIRED
The quorum becomes invalid.
Fresh recovery authorization is required.
There is no:
extend automatically
resume automatically
reuse previous approval
mechanism.
 
⸻
 
2U.20 Concurrent Recovery / Race Handling
Only one recovery ceremony may be authoritative for a given target and authority domain.
Concurrent ceremonies are resolved by:
current epoch
+
recovery_id
+
SCAR sequence
+
policy revision
If two ceremonies attempt to modify the same authority state:
first valid committed epoch transition
        |
        v
establishes new authority state
Any competing ceremony bound to the old epoch becomes:
STALE_REQUIRES_REAUTH
It cannot commit against the new epoch.
A ceremony already in progress does not gain priority merely because it started first.
 
⸻
 
2U.21 Failure Rules
Recovery MUST fail closed when:
owner unavailable
backup unavailable
quorum incomplete
identity unresolved
policy unavailable
epoch unresolved
known-good state unverifiable
SCAR unavailable
SCAR invalid
HSM unavailable
attestation invalid
key state invalid
request expired
request replay detected
scope changed
target changed
integrity mismatch
commit state ambiguous
No emergency bypass exists outside an explicitly governed recovery policy.
 
⸻
 
2U.22 Independent Verification
After recovery, an independent verifier checks:
Historical verification
Whether the recovery evidence was valid under the authority state that existed when the ceremony occurred.
Current verification
Whether the recovered authority is valid under the currently active:
identity
policy
epoch
key state
SCAR state
The verifier returns evidence:
VERIFIED
or:
INVALID
It does not return:
AUTHORIZED
and cannot issue an execution capability.
 
⸻
 
2U.23 Load-Bearing Invariants
RECOVERY-001
Recovery detection never authorizes recovery.

RECOVERY-002
The recovery target cannot authorize its own recovery.

RECOVERY-003
Recovery requires independent quorum.

RECOVERY-004
One identity cannot satisfy two quorum positions.

RECOVERY-005
Every recovery ceremony has a unique recovery_id.

RECOVERY-006
Every recovery request is request-bound and nonce-bound.

RECOVERY-007
Recovery authorization is finite and expires.

RECOVERY-008
Material recovery changes require fresh quorum approval.

RECOVERY-009
Known-good recovery state must be independently verified.

RECOVERY-010
Private keys never leave the HSM/enclave.

RECOVERY-011
Authority-changing recovery creates a new epoch.

RECOVERY-012
Old authority artifacts cannot authorize across the new epoch.

RECOVERY-013
Historical evidence survives key rotation and epoch transition.

RECOVERY-014
SCAR is required before privileged recovery begins.

RECOVERY-015
SCAR failure causes recovery denial.

RECOVERY-016
Recovery evidence is not authorization.

RECOVERY-017
Independent verification is not authorization.

RECOVERY-018
Concurrent recovery cannot bypass epoch ordering.

RECOVERY-019
Failed recovery leaves the target unavailable or quarantined.

RECOVERY-020
Recovery never silently resurrects expired, revoked, stale, or denied authorization.

RECOVERY-021
A completed recovery cannot be replayed.

RECOVERY-022
A changed recovery request invalidates prior quorum signatures.

RECOVERY-023
The owner cannot self-resolve an owner/authority conflict.

RECOVERY-024
Post-recovery validation must prove the normal authority chain is operational.

RECOVERY-025
Recovery cannot mutate policy, identity, epoch, key, or capability state outside the explicitly authorized ceremony scope.
 
⸻
 
2U.24 Executable Acceptance Tests
T2U-001
Valid owner + independent backup quorum
→ PASS

T2U-002
Owner signature only
→ DENY

T2U-003
Same identity used for both quorum positions
→ DENY

T2U-004
Recovery target attempts self-authorization
→ DENY

T2U-005
Unknown recovery_id
→ DENY

T2U-006
Reused recovery_id
→ DENY + RECOVERY_REPLAY_DETECTED

T2U-007
Expired recovery authorization
→ DENY

T2U-008
Modified recovery scope after signing
→ DENY

T2U-009
Modified target component after signing
→ DENY

T2U-010
Modified target epoch after signing
→ DENY

T2U-011
Invalid known-good digest
→ DENY + RECOVERY_VALIDATION_FAILED

T2U-012
Invalid SCAR chain
→ DENY

T2U-013
SCAR unavailable
→ DENY

T2U-014
HSM attestation invalid
→ DENY

T2U-015
Private key export attempted
→ DENY

T2U-016
Compromised/revoked old key used for new recovery authorization
→ DENY

T2U-017
Successful key re-enrollment
→ PASS

T2U-018
Authority-changing recovery without epoch transition
→ DENY

T2U-019
Old epoch capability presented after recovery
→ DENY

T2U-020
Old session presented after recovery
→ DENY

T2U-021
Historical pre-recovery SCAR signature checked against signing-time state
→ PASS

T2U-022
Current authorization checked against old epoch
→ DENY

T2U-023
Independent verifier reports valid recovery evidence
→ VERIFIED, NOT AUTHORIZED

T2U-024
Recovery evidence presented as execution authorization
→ DENY

T2U-025
Concurrent recovery attempts against same epoch
→ only one valid epoch transition may commit

T2U-026
Second recovery attempts commit after epoch transition
→ DENY + STALE_REQUIRES_REAUTH

T2U-027
Commit failure
→ target remains unavailable/quarantined

T2U-028
Post-recovery integrity mismatch
→ DENY + QUARANTINE

T2U-029
Owner unavailable
→ no privileged recovery

T2U-030
Owner conflict with recovery target
→ owner cannot self-resolve; backup path required

T2U-031
Fresh recovery after failed ceremony
→ requires new recovery_id + fresh quorum

T2U-032
Fresh authorization after successful recovery
→ requires fresh identity/session/capability/gate decision
 
⸻
 
2U.25 Acceptance Condition
Step 2U is CLOSED only when all of the following are executable and pass:
TRIGGER DETECTION
        +
IDENTITY VERIFICATION
        +
KNOWN-GOOD VERIFICATION
        +
INDEPENDENT QUORUM
        +
REQUEST BINDING
        +
SCAR PRE-COMMIT EVIDENCE
        +
KEY / HSM VALIDATION
        +
EPOCH TRANSITION
        +
ATOMIC RECOVERY COMMIT
        +
POST-RECOVERY VALIDATION
        +
INDEPENDENT VERIFICATION
        +
REPLAY / RACE TESTS
The resulting architecture is:
2F  Manifest Integrity
 ↓
2G  SCAR Integrity
 ↓
2H  Epoch Transition
 ↓
2I  Key Lifecycle
 ↓
2J  Historical Key-State Verification
 ↓
2K  HSM / Enclave
 ↓
2L  Identity Binding
 ↓
2M  Policy
 ↓
2N  Execution Adapter
 ↓
2O  Independent Verification
 ↓
2P  Verification Non-Transitivity
 ↓
2Q  Router
 ↓
2R  Liveness Boundary
 ↓
2S  Capability
 ↓
2T  Session
 ↓
2U  Recovery Ceremony
Load-bearing distinction: Step 2U does not create a second authorization path. It restores the prerequisites for the existing authorization path. After recovery, the system must still reach:
IDENTITY → POLICY → CAPABILITY → GATE → EPOCH → HSM → ADAPTER
before any privileged effect occurs.


I’m treating this as the canonical full-prose consolidation, not another summary. I’m preserving the locked terminology and authority boundaries already established. One limitation: the uploaded sync manifest contains titles/purposes rather than the complete historical prose, so where the original conversational wording is not recoverable verbatim, this version reconstructs the locked specification semantics rather than inventing new requirements.
SOVEREIGNTY AI
Master Specification — Full-Prose Consolidation
Scope: Steps 2A through 2U Status: Foundation specification locked Authority model: Owner-controlled, fail-closed Primary invariant: No component may authorize its own existence, authority, recovery, mutation, or execution.
 
⸻
 
0. FOUNDATIONAL AUTHORITY MODEL
The Sovereignty AI system is governed by a single non-transitive authority chain:
OWNER → IDENTITY → POLICY → CAPABILITY → GATE → EPOCH → HSM/ENCLAVE → EXECUTION ADAPTER → SCAR → INDEPENDENT VERIFIER
Each boundary has a distinct responsibility.
The owner establishes ultimate authority.
Identity establishes who is making or receiving an authorized request.
Policy determines what actions are permitted.
Capability constrains a request to a specific operation, scope, resource, and lifetime.
The gate converts validated identity, policy, capability, epoch, and request state into an authorization decision.
The epoch establishes the current authority state.
The HSM or enclave protects signing authority and non-exportable private keys.
The execution adapter is the only component permitted to translate an already-authorized decision into an external effect.
SCAR records immutable evidence of what occurred.
The independent verifier determines whether the resulting evidence is internally consistent with the enrolled trust state.
No downstream component may promote its own observation, health state, verification result, recovery result, session state, capability, or possession of a credential into authority.
The following distinctions are therefore fundamental:
	•	CAPABILITY ≠ AUTHORIZATION
	•	SESSION ≠ AUTHORIZATION
	•	HEALTHY ≠ AUTHORIZED
	•	VERIFIED ≠ AUTHORIZED
	•	RECOVERY DETECTED ≠ RECOVERY APPROVED
	•	RECOVERY COMPLETED ≠ AUTHORITY MUTATED
	•	EXECUTED ≠ VERIFIED
	•	VERIFIED ≠ COMPLETED
	•	PROVIDER IDENTITY ≠ OWNER AUTHORITY
	•	ROUTER DECISION ≠ AUTHORIZATION
	•	SCAR EVIDENCE ≠ AUTHORITY
Any unknown, malformed, stale, contradictory, unverifiable, or unauthorized condition fails closed.
 
⸻
 
2A. ROUTER AVAILABILITY AND INTEGRITY
The router is a routing component, not an authority component.
Router availability requires three independent signals:
	1.	Process availability.
	2.	Binary integrity.
	3.	Policy-version agreement.
The process health check uses a local process endpoint with a thirty-second monitoring interval and a five-second timeout.
Process availability alone is insufficient.
Router integrity is verified against an enrolled SHA-512 reference for the expected router binary. A digest mismatch is an integrity failure, not merely an availability failure.
The active router policy revision must match the policy revision enrolled by the authority system. A router running with an obsolete or unexpected policy revision is unavailable for authoritative routing.
The resulting states are:
	•	ROUTER_AVAILABLE
	•	ROUTER_UNAVAILABLE
	•	ROUTER_INTEGRITY_FAILURE
A process failure or policy mismatch produces ROUTER_UNAVAILABLE.
An integrity mismatch produces ROUTER_INTEGRITY_FAILURE, quarantine, and SCAR evidence.
The router may not declare itself recovered.
A local-safe fallback is permitted only when the fallback itself has been authorized by the gate. The fallback must be explicitly signed by the gate and must not impersonate a router signature.
The fallback has a maximum lifetime of three hundred seconds.
Router recovery requires a fresh process check, integrity check, identity check, policy-version check, and fresh signed routing decision.
A previous fallback cannot be silently extended.
If the router remains unavailable after the fallback lifetime expires, the fallback expires and the request becomes denied.
SCAR records fallback creation, expiration, supersession, or denial.
2A invariants
	•	Router health does not authorize execution.
	•	Router availability does not authorize execution.
	•	Router integrity does not authorize execution.
	•	A router signature cannot replace a gate authorization.
	•	A fallback cannot survive its defined lifetime.
	•	Router recovery does not restore stale authorization.
	•	Integrity failure produces quarantine rather than best-effort operation.
 
⸻
 
2B. GATE UNAVAILABLE
The authorization gate is a mandatory security boundary.
If the gate cannot be reached, its integrity cannot be verified, its policy cannot be established, or its authority state cannot be validated, privileged execution is denied.
There is no offline assumption that a previous authorization remains valid.
There is no cached authorization that survives an authority failure unless the governing specification explicitly defines a still-valid authorization whose validity has independently been verified. A gate outage does not extend the lifetime of any authorization.
No downstream component may substitute itself for the gate.
The execution adapter must not execute merely because:
	•	the request was previously approved,
	•	the router is healthy,
	•	the session is valid,
	•	the capability exists,
	•	the provider is healthy,
	•	the request is marked urgent,
	•	or recovery has begun.
When the gate becomes unavailable, the system enters a fail-closed state.
SCAR must record the denied condition when the SCAR boundary itself remains available. If SCAR is unavailable, the authoritative transition or execution is also denied rather than buffered for later.
 
⸻
 
2C. GATE RECOVERY CEREMONY
Gate recovery is itself an authority-sensitive operation.
Recovery cannot automatically return the gate to an available state.
The recovery ceremony begins with owner validation.
The owner must receive and repeat back the relevant recovery state and challenge phrase.
The owner then receives the decision card containing the proposed recovery action, relevant risks, consequences, and alternatives.
The owner may:
	•	Confirm.
	•	Discuss.
	•	Cancel.
Confirmation produces a fresh authorization event.
If authority is invalid, the existing authority is revoked according to the key lifecycle rules. A replacement authority key is generated inside the HSM or enclave and enrolled under owner authority.
If gate integrity has failed, the expected binary is independently verified or rebuilt, and the resulting binary digest must be explicitly enrolled.
The previous authority state and previous integrity evidence are preserved.
Gate availability is not declared until the required recovery signals pass:
	•	process,
	•	integrity,
	•	policy,
	•	authority.
A recovered gate must receive a fresh authority state and fresh policy validation.
Pending requests do not automatically resume.
Denied requests remain denied.
Requests whose authorization became stale during recovery require fresh authorization.
Recovery events include:
	•	GATE_RECOVERY_STARTED
	•	GATE_RECOVERY_VALIDATED
	•	GATE_AVAILABLE
	•	AUTHORIZATION_REISSUED
	•	KEY_REVOKED
	•	KEY_ENROLLED
No recovery operation may use recovery itself as authority.
 
⸻
 
2D. OWNER UNAVAILABILITY
The owner remains the ultimate authority.
If owner authorization is unavailable, privileged execution cannot proceed.
The system may detect owner absence, alert the owner, preserve evidence, and transition pending requests into a stale state.
It may not authorize privileged execution merely because an owner has not responded.
Pending requests become:
STALE_REQUIRES_REAUTH
when the owner authority required for the request is no longer valid.
A dead-man or watchdog mechanism is strictly an observation and notification mechanism.
It may:
	•	monitor health,
	•	monitor attestation,
	•	detect loss of expected owner availability,
	•	generate alerts.
It may not:
	•	authorize execution,
	•	mutate policy,
	•	rotate keys by itself,
	•	release quarantine,
	•	restore authority,
	•	or resume pending requests.
Owner return requires a fresh request and fresh authorization.
An owner outage that changes authority state produces an epoch transition so stale authorization artifacts cannot survive across the boundary.
There is no replay of authorization created before the authority transition.
 
⸻
 
2E. FILE RECOVERY AND DEDUPLICATION
File recovery operates only from verified state.
Recovery must first establish the integrity of the authoritative manifest.
The recovery engine may not infer desired state from directory contents, timestamps, filenames, partial metadata, or unverified copies.
Deduplication is performed only against verified manifest entries.
A recovery operation must preserve ownership, provenance, file identity, and integrity information.
Recovery does not grant permission to mutate state.
The authority required to restore files remains separate from the recovery mechanism that performs the technically authorized restoration.
Any failed integrity check causes the recovery operation to stop rather than selecting a best-effort substitute.
 
⸻
 
2F. MANIFEST INTEGRITY
The manifest is a cryptographically verified description of authoritative file state.
A manifest contains:
	•	manifest_id
	•	version
	•	epoch
	•	entries
	•	previous_manifest_hash
	•	manifest_hash
	•	signature
	•	key_id
Each entry contains:
	•	file_path
	•	BLAKE3 digest
	•	size
	•	timestamp
	•	owner identity
Canonical serialization uses:
	•	sorted keys,
	•	no unnecessary whitespace,
	•	UTF-8 encoding,
	•	no trailing newline.
The manifest hash is computed over the exact canonical bytes.
Each manifest links to the previous manifest through previous_manifest_hash.
Verification requires:
	1.	Canonical serialization.
	2.	Manifest hash verification.
	3.	Signature verification.
	4.	Verification against an enrolled signing key.
	5.	Previous-manifest linkage verification.
	6.	Epoch consistency verification.
If any of these fail, the manifest is invalid.
The result is:
MANIFEST_INVALID
Recovery and deduplication halt.
The system must not attempt a best-guess restore from an invalid manifest.
Manifest changes themselves require authorization.
A valid manifest describes state; it does not authorize mutation.
 
⸻
 
2G. SCAR CHAIN INTEGRITY
SCAR is the immutable evidence layer.
Every authoritative action must produce evidence containing, at minimum:
	•	event identifier,
	•	sequence,
	•	event class,
	•	event type,
	•	who,
	•	what,
	•	when,
	•	where,
	•	why,
	•	how,
	•	authorization,
	•	memory loaded,
	•	network accessed,
	•	files changed,
	•	result,
	•	previous entry hash,
	•	entry hash,
	•	signature,
	•	key identifier.
Canonical serialization follows the same deterministic requirements used by other signed artifacts.
The SCAR verifier checks:
	•	entry hash,
	•	signature,
	•	enrolled key,
	•	previous-entry linkage,
	•	monotonic sequence,
	•	appropriate epoch and key-state relationships.
Historical entries remain valid according to the authority state that existed when they were created.
A current key revocation does not retroactively corrupt historical evidence.
If the chain is corrupted:
SCAR_CHAIN_INVALID
is emitted.
Dependent verification stops.
There is no repair-in-place operation and no best-effort reconstruction presented as authoritative evidence.
If SCAR is unavailable, authoritative state transitions and execution are denied.
The system does not execute now and promise to log later.
SCAR recovery itself is controlled.
The previous valid chain remains preserved.
A recovered chain begins with a recovery event linked to the last valid evidence boundary.
SCAR is append-only.
Existing entries are not silently modified or deleted.
 
⸻
 
2H. EPOCH TRANSITION
An epoch represents an authority-state boundary.
An epoch contains:
	•	epoch_id
	•	previous_epoch_id
	•	transition trigger
	•	timestamp
	•	owner signature
	•	key identifier
	•	epoch hash
	•	signature
Epoch transitions occur only for authority-relevant events, including:
	•	owner recovery,
	•	key rotation,
	•	policy change,
	•	authority-state change,
	•	SCAR chain recovery.
Routine health checks do not advance the epoch.
Normal gate decisions do not advance the epoch.
Manifest updates do not advance the epoch.
Router outages do not independently advance the epoch.
The previous epoch becomes sealed when the new epoch is committed.
Requests authorized under the old epoch become stale if the epoch changes before execution.
Denied requests remain denied.
In-flight requests require fresh authorization after the epoch transition.
Historical artifacts remain verifiable against their signing-time epoch.
Current authority must match the active epoch.
Therefore:
Historical evidence survives epoch transition. Current authority does not.
 
⸻
 
2I. KEY LIFECYCLE
Cryptographic signing authority is managed independently from runtime components.
A key record contains:
	•	key_id
	•	algorithm
	•	purpose
	•	enrolled epoch
	•	expiration epoch
	•	revocation state
	•	revocation epoch
	•	public key
	•	enrollment signature
	•	enrolling authority
Private keys must remain inside the HSM or enclave.
Keys are generated there.
Keys are used there.
Private key material is not exported to application components.
Rotation occurs on defined schedules or security triggers.
Triggers include:
	•	scheduled rotation,
	•	gate authority invalidity,
	•	gate integrity failure,
	•	owner key compromise,
	•	authority epoch transition.
A replacement key must be generated and enrolled under the required authority.
The previous key is revoked when appropriate.
The resulting transition is recorded in SCAR.
Revocation blocks future authority use.
It does not erase historical evidence.
Expiration blocks future signing where the policy requires expiration enforcement.
It does not retroactively invalidate signatures that were valid when created.
Historical verification must therefore resolve the key state as it existed at signing time.
 
⸻
 
2J. KEY-STATE AND HISTORICAL VERIFICATION
Verification operates in two distinct modes.
Historical evidence verification
The verifier determines whether an artifact was valid when created.
It checks:
	•	key existence,
	•	algorithm,
	•	purpose,
	•	enrollment,
	•	signing-time authority state,
	•	revocation state at signing time,
	•	expiration state at signing time,
	•	epoch relationship,
	•	key-state history.
A key that is revoked today may still have produced valid historical evidence.
Current authority verification
Current authority requires:
	•	active epoch,
	•	active key,
	•	valid key purpose,
	•	current policy,
	•	available gate,
	•	valid SCAR,
	•	valid authorization,
	•	request freshness.
An artifact from an old epoch cannot authorize a current action merely because its signature remains cryptographically valid.
The governing rule is:
HISTORY SURVIVES KEY ROTATION. AUTHORITY DOES NOT.
Cryptographic validity and current authorization are therefore deliberately separated.
 
⸻
 
2K. HSM / ENCLAVE INTERFACE
The HSM or enclave is the protected cryptographic authority boundary.
It must protect non-exportable private keys and restrict cryptographic operations to authorized contexts.
Key generation, signing, enrollment, rotation, and revocation-related operations must be bound to the applicable authority state.
The HSM does not decide whether a requested real-world action is permitted.
It proves cryptographic possession and performs an authorized cryptographic operation.
HSM attestation is evidence of the cryptographic boundary’s state.
Attestation does not independently authorize execution.
The execution chain remains:
owner → identity → policy → capability → gate → epoch → HSM → adapter → SCAR → verifier
Failure of HSM attestation, key state, algorithm requirements, epoch binding, or request binding produces a fail-closed result.
 
⸻
 
2L. IDENTITY BINDING
Identity establishes who is exercising authority.
Identity is not inferred from possession of a device, session, token, network location, model identity, provider certificate, or UI state.
The owner identity is cryptographically bound to the relevant authority keys and authorization state.
Identity verification is independent from policy evaluation.
A valid identity does not automatically authorize an action.
Identity must be bound to the specific request and applicable authority state.
Replay protection applies to authorization artifacts.
Forged, mismatched, stale, or contradictory identity information produces a fail-closed result.
Identity establishes provenance.
It does not grant unlimited authority.
The governing relationship is:
identity establishes who; policy establishes what; capability constrains scope; gate authorizes the request.
 
⸻
 
2M. POLICY LAYER
Policy defines what actions are permitted under what conditions.
Policy is versioned and cryptographically attributable.
A request must identify the applicable policy revision.
The gate must verify that the request is evaluated under the current policy revision.
A component cannot substitute an older policy merely because it is locally available.
Policy determines permitted operations but does not itself execute them.
Policy also cannot override owner authority requirements.
A policy decision cannot bypass the identity boundary, capability boundary, epoch boundary, HSM boundary, execution adapter, or SCAR requirements.
Policy changes are authority mutations.
A policy change therefore requires the applicable authority ceremony, epoch handling, and SCAR evidence.
Policy state and runtime state must remain independently verifiable.
 
⸻
 
2N. EXECUTION ADAPTER
The execution adapter is the single boundary between authorization and real-world effect.
The adapter does not authorize.
It does not reinterpret policy.
It does not expand scope.
It does not convert a health state into permission.
Before execution, the adapter must verify:
	•	valid gate decision,
	•	decision epoch is active,
	•	current policy revision,
	•	fresh identity bound to the request,
	•	key validity,
	•	HSM attestation,
	•	SCAR availability and validity,
	•	adapter identity,
	•	exact authorized scope.
Any failure produces no execution.
The adapter executes exactly the scope authorized by the gate.
After execution it verifies the resulting effect, scope, side effects, files changed, and applicable evidence.
A scope violation results in:
	•	immediate halt,
	•	quarantine where applicable,
	•	SCAR evidence,
	•	owner notification,
	•	fresh authorization before any further privileged action.
The adapter has its own identity and key.
Its identity proves what adapter performed an operation.
It does not prove that the operation was authorized.
If the adapter is unavailable, privileged execution is denied.
There is no unauthorized queue, delayed privileged buffer, or automatic offline execution.
Execution events include:
	•	EXECUTION_STARTED
	•	EXECUTION_COMPLETED
	•	EXECUTION_FAILED
	•	EXECUTION_SCOPE_VIOLATION
	•	EXECUTION_HALTED
	•	EXECUTION_QUARANTINED
 
⸻
 
2O. INDEPENDENT VERIFICATION
The independent verifier is outside the authority path.
Its purpose is to determine whether evidence is consistent with the enrolled trust state.
It verifies artifacts.
It does not authorize them.
It does not repair them.
It does not reinterpret policy.
It does not transform a failed verification result into a pass.
The verifier may report:
	•	valid,
	•	invalid,
	•	inconsistent,
	•	unknown.
The verifier’s result is evidence.
It is not an authorization token.
Therefore:
VERIFIED ≠ AUTHORIZED
A verified artifact must still pass the current authority chain before it can cause execution.
 
⸻
 
2P. VERIFICATION RESULT NON-TRANSITIVITY
A verification result is itself non-authoritative.
A component may receive a signed verification result stating that an artifact was valid.
That result cannot be reused as a general-purpose authorization credential.
Verification proves consistency with the verifier’s specified trust state.
Authorization requires a separate gate decision bound to:
	•	request,
	•	identity,
	•	capability,
	•	policy,
	•	epoch,
	•	freshness,
	•	and applicable authority.
A valid verification result therefore cannot authorize:
	•	execution,
	•	key rotation,
	•	epoch transition,
	•	policy change,
	•	quarantine release,
	•	owner replacement,
	•	recovery completion,
	•	or any other authority mutation.
This prevents a verifier from becoming an indirect authorization service.
The rule is:
Evidence can prove. Evidence cannot authorize.
 
⸻
 
2Q. ROUTER
The router provides deterministic routing.
It is not an authority.
A routing artifact contains:
	•	route identifier,
	•	request identifier,
	•	request type,
	•	target component,
	•	gate decision identifier,
	•	epoch,
	•	policy revision,
	•	route hash,
	•	signature,
	•	key identifier.
Routing classification is deterministic.
It is based on defined request properties such as:
	•	request type,
	•	capability,
	•	target,
	•	sensitivity.
The router does not use heuristic inference to create authority.
The router cannot authorize execution.
Every route is bound to the applicable gate decision.
The gate verifies:
	•	signature,
	•	query/request hash,
	•	policy revision,
	•	selected route,
	•	user identity,
	•	gate decision binding.
A mismatch produces denial and SCAR evidence.
The router cannot manufacture a gate signature.
If the router is unavailable, the 2A fallback rules apply.
 
⸻
 
2R. LIVENESS MONITOR BOUNDARY
The liveness monitor is an observation boundary.
Its responsibilities are limited to:
	•	observing health,
	•	verifying freshness,
	•	classifying observed failure,
	•	generating alerts.
It cannot:
	•	authorize,
	•	recover,
	•	mutate authority state,
	•	rotate keys,
	•	change policy,
	•	release quarantine,
	•	reactivate components,
	•	or resume stale authorization.
The monitor therefore has no authority-transitive relationship to the gate.
The following invariants are mandatory:
HEALTHY ≠ AUTHORIZED
RECOVERY DETECTED ≠ RECOVERY APPROVED
A monitor may report that a provider, router, gate, adapter, or other component appears healthy.
The authorization system must independently establish whether the component is trusted and whether the requested operation is authorized.
Race conditions are resolved by the authoritative state transition mechanism rather than by whichever observer reports first.
A later health event cannot overwrite an already committed authority decision.
A recovery observation cannot release a quarantine created by an authoritative security boundary.
 
⸻
 
2S. CAPABILITY MODEL
A capability is a constrained cryptographic request object.
It identifies the operation and limits its scope.
A capability may include:
	•	request identity,
	•	capability identifier,
	•	permitted operation,
	•	resource or scope,
	•	epoch,
	•	policy revision,
	•	expiration,
	•	request binding,
	•	identity binding,
	•	signature.
Possession of a capability does not constitute authorization.
A capability may be valid but unusable because:
	•	the epoch changed,
	•	the policy changed,
	•	the identity changed,
	•	the request expired,
	•	the gate is unavailable,
	•	the owner authority changed,
	•	the capability was already consumed,
	•	or another required boundary failed.
The gate evaluates the capability against all other authority requirements.
Therefore:
CAPABILITY ≠ AUTHORIZATION
Only the gate produces the executable authorization decision.
Capabilities are request-bound and must not become reusable bearer authority.
 
⸻
 
2T. SESSION MODEL
A session provides context.
It does not provide authority.
Session validity cannot substitute for:
	•	identity verification,
	•	capability validation,
	•	policy evaluation,
	•	epoch validation,
	•	gate authorization,
	•	HSM validation,
	•	or execution-adapter checks.
The complete relationship is:
session = context
capability = constraints
identity = provenance
policy = permitted action
epoch = current authority state
gate = authorization
adapter = execution
SCAR = evidence
verifier = evidence checking
A valid session can contain an unauthorized request.
A valid session can survive while an authorization expires.
A session must not be treated as proof that a previously authorized action remains authorized.
Authority is always evaluated against the current request and applicable current authority state.
 
⸻
 
2U. RECOVERY STATE TRANSITION CONTRACT
2U.1 Load-bearing invariant
RECOVERY STATE ≠ AUTHORITY STATE
Recovery describes the state of a recovery process.
Authority describes what the system is permitted to do.
Recovery may detect, validate, quarantine, request owner approval, execute an already-authorized recovery operation, verify its result, and report completion.
Recovery may not independently:
	•	activate an epoch,
	•	enroll a key,
	•	revoke a key,
	•	change policy,
	•	restore authorization,
	•	release quarantine,
	•	authorize execution,
	•	reactivate a component,
	•	or otherwise mutate authority.
Every authority mutation requires its own authority path.
That means:
policy → gate → owner/authority → authority mutation → SCAR
Recovery can request such a mutation.
Recovery cannot become the authority that performs it.
 
⸻
 
2U.2 Recovery state machine
The canonical recovery state machine is:
NORMAL
   │
   ▼
RECOVERY_DETECTED
   │
   ▼
RECOVERY_PENDING
   │
   ▼
RECOVERY_VALIDATING
   │
   ▼
RECOVERY_AWAITING_AUTHORITY
   │
   ▼
RECOVERY_AUTHORIZED
   │
   ▼
RECOVERY_EXECUTING
   │
   ▼
RECOVERY_VERIFIED
   │
   ▼
RECOVERY_COMPLETED
   │
   ▼
NORMAL
Alternate terminal or quarantine states include:
RECOVERY_CANCELLED
RECOVERY_DENIED
RECOVERY_FAILED
RECOVERY_ABORTED
QUARANTINED
Each transition is evaluated from the current state.
A transition requires:
	•	current state,
	•	valid trigger,
	•	validated evidence,
	•	current policy revision,
	•	current epoch,
	•	request identifier,
	•	transition identifier.
An invalid transition is denied and produces:
RECOVERY_TRANSITION_INVALID
There is no implicit transition merely because a component reports itself healthy.
 
⸻
 
2U.3 Recovery authority boundary
Recovery may request:
	•	key rotation,
	•	epoch transition,
	•	policy change,
	•	quarantine release,
	•	component reactivation.
Each request becomes a separate authority operation.
Each operation requires its own:
	•	policy evaluation,
	•	capability,
	•	gate decision,
	•	owner authorization where required,
	•	epoch handling,
	•	SCAR evidence.
RECOVERY_COMPLETED therefore does not imply that any authority mutation occurred.
A recovery can complete successfully while an authority mutation request remains denied.
A recovery can be verified while quarantine remains active.
A recovery can be healthy while the component remains unauthorized.
 
⸻
 
2U.4 Canonical recovery events
Recovery events include:
	•	RECOVERY_DETECTED
	•	RECOVERY_STARTED
	•	RECOVERY_VALIDATION_STARTED
	•	RECOVERY_VALIDATION_PASSED
	•	RECOVERY_VALIDATION_FAILED
	•	RECOVERY_AUTHORITY_REQUESTED
	•	RECOVERY_AUTHORIZED
	•	RECOVERY_DENIED
	•	RECOVERY_CANCELLED
	•	RECOVERY_EXECUTION_STARTED
	•	RECOVERY_EXECUTION_FAILED
	•	RECOVERY_EXECUTION_VERIFIED
	•	RECOVERY_COMPLETED
	•	RECOVERY_QUARANTINED
	•	RECOVERY_RELEASE_REQUESTED
	•	RECOVERY_RELEASE_AUTHORIZED
	•	RECOVERY_RELEASE_DENIED
	•	RECOVERY_FAILED
	•	RECOVERY_ABORTED
	•	RECOVERY_TRANSITION_INVALID
Recovery events use normalized result semantics.
Canonical results include:
	•	DETECTED
	•	PENDING
	•	VALIDATING
	•	READY
	•	AUTHORIZED
	•	DENIED
	•	CANCELLED
	•	EXECUTING
	•	VERIFIED
	•	COMPLETED
	•	FAILED
	•	QUARANTINED
	•	ABORTED
Ambiguous values such as OK, GOOD, RECOVERED, SUCCESS, HEALTHY, or PASS must not be used as authority-state semantics without an explicit mapping.
 
⸻
 
2U.5 Recovery event schema
A canonical recovery event contains:
	•	event_id
	•	event_class
	•	event_type
	•	recovery_id
	•	request_id
	•	component_id
	•	from_state
	•	to_state
	•	trigger
	•	who
	•	what
	•	when
	•	where
	•	why
	•	how
	•	epoch
	•	policy_revision
	•	authority_mutation
	•	gate_decision_id
	•	result
	•	previous_entry_hash
	•	entry_hash
	•	signature
	•	key_id
The event is canonicalized and incorporated into the append-only SCAR chain.
 
⸻
 
2U.6 Authority mutation record
Authority mutations have a separate record.
The record contains:
	•	authority_mutation_id
	•	recovery_id
	•	request_id
	•	mutation_type
	•	previous state hash,
	•	new state hash,
	•	previous epoch,
	•	new epoch where applicable,
	•	gate decision identifier,
	•	owner signature,
	•	result.
A committed mutation is recorded as:
COMMITTED
The recovery process cannot self-commit this record.
 
⸻
 
2U.7 Atomicity
A state transition and its required SCAR evidence must commit atomically.
If the required SCAR evidence cannot be committed, the authoritative transition does not commit.
The system must not enter an authority state that cannot be proven afterward.
This prevents:
state changed
    +
no evidence
from becoming an accepted system state.
The correct behavior is:
state transition
      +
SCAR evidence
      ↓
commit together
or:
failure
      ↓
neither commits
 
⸻
 
2U.8 Concurrency
Only one active recovery lease or generation may control a component’s recovery transition at a time.
Competing transitions do not use last-writer-wins semantics.
The first valid transition that commits under the correct authority state becomes authoritative.
A competing stale or conflicting transition produces:
RECOVERY_TRANSITION_INVALID
Concurrency cannot be used to bypass the authority boundary.
 
⸻
 
2U.9 Epoch interaction
If the active epoch changes while recovery is underway, any authorization bound to the previous epoch becomes stale.
Recovery must obtain fresh authorization under the new epoch.
Historical evidence remains valid according to its signing-time epoch and key state.
Therefore, an epoch transition does not destroy historical recovery evidence.
It invalidates stale current authority.
 
⸻
 
2U.10 Key rotation interaction
Recovery may identify a need for key rotation.
It may request rotation.
It may not perform the rotation merely because the recovery logic determined that rotation would be desirable.
Key rotation follows the independent key lifecycle and authority process.
The resulting key state, epoch state, and SCAR evidence must be independently verifiable.
 
⸻
 
2U.11 Quarantine release
Quarantine release is an authority mutation.
A component reporting itself healthy does not release quarantine.
A recovery verifier reporting successful validation does not release quarantine.
A liveness monitor reporting recovery does not release quarantine.
The release requires a separate request, policy evaluation, gate decision, and owner authorization where required.
The release is separately recorded in SCAR.
 
⸻
 
2U.12 Core recovery distinctions
The following distinctions are mandatory:
RECOVERY DETECTED ≠ RECOVERY APPROVED
RECOVERY VALIDATED ≠ AUTHORITY MUTATED
RECOVERY AUTHORIZED ≠ EXECUTED
EXECUTED ≠ VERIFIED
VERIFIED ≠ COMPLETED
COMPLETED ≠ AUTHORITY MUTATED
HEALTHY ≠ AUTHORIZED
 
⸻
 
3. CROSS-STEP AUTHORITY CONTRACT
All twenty-one steps share the following control model.
A request begins as an untrusted request.
Identity is established.
The applicable policy is resolved.
A capability constrains the operation.
The gate evaluates the complete request.
The active epoch is checked.
Cryptographic authority is obtained through the protected key boundary.
The execution adapter performs exactly the authorized operation.
SCAR records the resulting evidence.
An independent verifier validates that evidence.
At no point may a downstream result become upstream authority.
The system therefore rejects authority transitivity.
A provider cannot authorize itself.
A router cannot authorize itself.
A recovery service cannot authorize itself.
A verifier cannot authorize itself.
A session cannot authorize itself.
A capability cannot authorize itself.
A health monitor cannot authorize itself.
An execution adapter cannot authorize itself.
A cryptographic key cannot authorize an operation simply because it exists.
Only the designated authority path can produce executable authorization.
 
⸻
 
4. FAILURE MODEL
The default state for uncertainty is denial.
The following conditions are fail-closed:
	•	unknown identity,
	•	identity mismatch,
	•	invalid policy,
	•	stale policy,
	•	invalid capability,
	•	stale capability,
	•	invalid epoch,
	•	stale epoch,
	•	revoked key,
	•	expired key where signing is no longer permitted,
	•	missing HSM attestation,
	•	invalid gate state,
	•	router integrity failure,
	•	unavailable gate,
	•	unavailable adapter,
	•	invalid manifest,
	•	invalid SCAR chain,
	•	missing required SCAR evidence,
	•	invalid recovery transition,
	•	replayed request,
	•	replayed authorization,
	•	conflicting authority state,
	•	malformed signed artifact,
	•	invalid signature,
	•	policy mismatch,
	•	request/authorization mismatch.
The system must not reinterpret an unknown result as success.
 
⸻
 
5. REPLAY PROTECTION
Authorization is request-bound.
Each authoritative request receives a unique request identifier.
The identifier cannot be reused to obtain a second execution.
Authorization artifacts are single-use where defined by the governing capability or gate contract.
Replay attempts are denied and recorded.
An epoch transition invalidates authorizations bound to the previous current authority state.
An outage does not extend authorization lifetime.
A recovery does not replay authorization created before recovery.
A successful historical verification cannot be replayed as current authority.
 
⸻
 
6. SCAR EVIDENCE REQUIREMENT
Every authority-relevant transition must have attributable evidence.
The evidence must establish the five Ws and one H:
	•	who,
	•	what,
	•	when,
	•	where,
	•	why,
	•	how.
It must additionally record:
	•	authorization,
	•	memory loaded,
	•	network accessed,
	•	files changed,
	•	result,
	•	applicable identity,
	•	policy,
	•	epoch,
	•	request identifier,
	•	relevant key identifier.
Evidence must be cryptographically linked to prior evidence.
Evidence is not optional merely because an operation appears harmless.
The absence of evidence is not evidence of success.
 
⸻
 
7. INDEPENDENT VERIFICATION CONTRACT
Independent verification must answer:
“Is the evidence consistent with the enrolled trust state and the rules applicable to that artifact?”
It must not answer:
“Should I allow the operation?”
Authorization remains the responsibility of the authority chain.
This separation prevents verification infrastructure from becoming an implicit policy engine or authority bypass.
 
⸻
 
8. ACCEPTANCE TEST CONTRACT
The complete acceptance suite must exercise the authority boundaries rather than merely checking that components return expected strings.
Acceptance tests must demonstrate that:
	1.	Invalid identity is rejected.
	2.	Forged identity is rejected.
	3.	Identity mismatch is rejected.
	4.	Stale authorization is rejected.
	5.	Replayed authorization is rejected.
	6.	Capability possession alone cannot authorize.
	7.	Session validity alone cannot authorize.
	8.	Router health alone cannot authorize.
	9.	Provider health alone cannot authorize.
	10.	Verification alone cannot authorize.
	11.	Recovery detection alone cannot authorize.
	12.	Recovery completion alone cannot mutate authority.
	13.	Key rotation requires independent authority.
	14.	Epoch transition requires independent authority.
	15.	Quarantine release requires independent authority.
	16.	Policy changes require independent authority.
	17.	Gate unavailability produces denial.
	18.	SCAR unavailability prevents authoritative execution.
	19.	SCAR corruption halts dependent verification.
	20.	Manifest corruption halts recovery.
	21.	HSM failure produces denial.
	22.	Adapter scope violation halts execution.
	23.	Historical evidence remains valid after key rotation when valid at signing time.
	24.	Historical evidence does not become current authority.
	25.	Old-epoch authorization becomes stale after an epoch transition.
	26.	Current authorization requires the active epoch.
	27.	Competing recovery transitions cannot both commit.
	28.	Invalid recovery transitions are rejected.
	29.	Owner denial remains denial.
	30.	Provider certificate failure produces quarantine rather than implicit recovery.
	31.	Router integrity failure produces quarantine.
	32.	Router fallback expires.
	33.	Router recovery requires fresh validation.
	34.	Health recovery does not automatically release quarantine.
	35.	A valid verification result cannot be replayed as authorization.
	36.	An execution adapter cannot expand gate scope.
	37.	A provider cannot substitute its identity for owner authority.
	38.	A liveness monitor cannot mutate authority.
	39.	A capability cannot survive an authority transition when its epoch is stale.
	40.	SCAR preserves historical evidence across key rotation.
	41.	Current key revocation blocks future authority use.
	42.	Expired authority cannot sign new authorization.
	43.	Old signatures remain historically verifiable when valid at signing time.
	44.	A policy revision mismatch is rejected.
	45.	A router route not bound to the gate decision is rejected.
	46.	An execution request with a mismatched identity is rejected.
	47.	A request with an invalid request identifier is rejected.
	48.	A duplicate request identifier is rejected where single-use semantics apply.
	49.	A malformed canonical artifact is rejected.
	50.	A modified signed artifact fails verification.
	51.	A modified previous hash fails chain verification.
	52.	A modified sequence fails chain verification.
	53.	A modified epoch fails applicable verification.
	54.	A modified policy revision fails applicable verification.
	55.	A recovery state transition without SCAR fails.
	56.	A recovery transition from an invalid state fails.
	57.	Recovery cannot directly activate a key.
	58.	Recovery cannot directly revoke a key.
	59.	Recovery cannot directly change policy.
	60.	Recovery cannot directly advance an epoch.
	61.	Recovery cannot directly release quarantine.
	62.	Recovery cannot directly authorize execution.
	63.	Recovery cannot directly reactivate a component.
	64.	Gate recovery requires the owner ceremony.
	65.	Gate recovery cannot replay denied requests.
	66.	Gate recovery cannot silently revive pending requests.
	67.	Owner unavailability produces stale authorization rather than automatic continuation.
	68.	Owner return requires fresh authorization.
	69.	A current healthy component can remain unauthorized.
	70.	A verified component can remain quarantined.
	71.	A completed recovery can remain denied for authority mutation.
	72.	An authorized action that experiences an epoch transition before execution becomes stale.
	73.	A concurrent stale mutation cannot overwrite a committed mutation.
	74.	A failed mutation leaves the previous authoritative state intact.
	75.	An authority mutation produces its own evidence.
	76.	Recovery evidence identifies the recovery operation independently from authority mutation evidence.
	77.	Historical verification resolves key state at signing time.
	78.	Current verification resolves active key and epoch state.
	79.	Independent verification cannot grant authority.
	80.	No component can authorize its own existence.
	81.	No component can promote health to authority.
	82.	No component can promote verification to authority.
	83.	No component can promote recovery to authority.
	84.	No component can promote capability possession to authority.
	85.	No component can promote session validity to authority.
	86.	The complete owner-to-verifier authority chain remains intact.
 
⸻
 
9. BUILD ACCEPTANCE
The specification is considered implemented only when the repository contains executable enforcement corresponding to the contractual boundaries.
Documentation alone does not constitute enforcement.
A green test that exercises only mocked success paths does not constitute proof of authority enforcement.
Acceptance evidence must demonstrate both permitted and denied paths.
For every critical boundary, the test suite must show:
VALID REQUEST
    ↓
VALIDATE
    ↓
AUTHORIZE
    ↓
EXECUTE
    ↓
SCAR
    ↓
VERIFY
and:
INVALID / STALE / UNKNOWN REQUEST
    ↓
FAIL CLOSED
    ↓
NO EXECUTION
    ↓
SCAR DENIAL EVIDENCE
Where SCAR itself is unavailable, the system must fail closed rather than silently executing and logging later.
 
⸻
 
10. CONSOLIDATED SYSTEM INVARIANTS
The load-bearing invariants of the consolidated system are:
Execution Permission ≠ State Permission ≠ Retention Permission
Recovery State ≠ Authority State
Capability ≠ Authorization
Session ≠ Authorization
Verified ≠ Authorized
Healthy ≠ Authorized
Recovery Detected ≠ Recovery Approved
Recovery Completed ≠ Authority Mutated
Provider Identity ≠ Owner Authority
Router ≠ Authority
Liveness Monitor ≠ Authority
Execution Adapter ≠ Authority
SCAR Evidence ≠ Authority
Historical Validity ≠ Current Authority
Key Validity at Signing Time ≠ Current Key Validity
Epoch History ≠ Current Epoch
Owner Absence ≠ Authorization
Possession ≠ Permission
Cryptographic Validity ≠ Operational Authorization
 
⸻
 
11. FINAL AUTHORITY CHAIN
The complete production authority chain is:
OWNER
  │
  ▼
IDENTITY
  │
  ▼
POLICY
  │
  ▼
CAPABILITY
  │
  ▼
GATE
  │
  ▼
EPOCH
  │
  ▼
HSM / ENCLAVE
  │
  ▼
EXECUTION ADAPTER
  │
  ▼
SCAR
  │
  ▼
INDEPENDENT VERIFIER
Observation and coordination planes remain outside the authority chain:
                 ┌───────────────┐
                 │ LIVENESS      │
                 │ MONITOR       │
                 └───────┬───────┘
                         │ observes
                         ▼

ROUTER ───────────────► GATE ◄────────────── RECOVERY
   │                     │                       │
   │ routes              │ authorizes           │ requests
   │                     │                       │
   ▼                     ▼                       ▼
COMPONENTS            EPOCH/HSM             AUTHORITY
                                               │
                                               ▼
                                            OWNER
These components may observe, classify, route, validate, or request.
They do not acquire authority merely by performing those functions.
 
⸻
 
12. FINAL SPECIFICATION RULE
The governing rule for the entire Sovereignty AI architecture is:
Nothing authorizes its own existence.
Every authority-bearing operation must terminate at the owner-controlled authority chain.
Every recovery path must remain subordinate to authority.
Every cryptographic artifact must remain bound to its applicable identity, request, policy, epoch, and key state.
Every execution must have an authorization decision before effect.
Every authority-relevant effect must produce attributable SCAR evidence.
Every historical artifact must remain verifiable according to the trust state that existed when it was created.
Every current action must satisfy the current authority state.
Every independent verifier must remain independent from authorization.
Unknown, stale, invalid, contradictory, or unverifiable state results in denial.
RECOVERY MAY REQUEST AUTHORITY. RECOVERY MAY NOT BECOME AUTHORITY.
EVIDENCE MAY PROVE. EVIDENCE MAY NOT AUTHORIZE.
HISTORY SURVIVES KEY ROTATION. AUTHORITY DOES NOT.
The owner remains the final authority.
This is the full-prose master body suitable for turning into the canonical artifact. The next mechanical step is to place this exact prose into the master-spec artifact, canonicalize it byte-for-byte, then compute the new SHA-512 and regenerate the sync manifest so the manifest actually represents the full document rather than the title/purpose compression.
