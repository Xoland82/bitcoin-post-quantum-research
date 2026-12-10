# C1-S1-04 — Bounded recovery, rollback and rotation assurance

2026-12-10 | BOUNDED FINITE VALIDATION and conditional impossibility argument | baseline `39998edfe0ea6d4f153ea55ca0f09c64dd7a2e59`. Extends [S1-03](../round-03/README.md); one numbered round.

## Model and proof obligations

One fixed synthetic grant, authoritative record (used, revoked), volatile local cache, optional backup. The authoritative record is assumed authenticated, durable, non-rollbackable and atomically updated with the abstract effect. These are premises, not implemented properties. Access to that record can be lost and restored. A local crash erases the cache. Restoration rebuilds it from the current authoritative record; the backup is never authority for consumption. Rotation revokes this grant without issuing a new one. Only the matching request is eligible; wrong/stale requests are denied. No cryptographic keys, actual signatures, distributed consensus or external effects are modeled.

**Safety theorem under the premises.** A new effect requires current authority, an unused and unrevoked grant, matching request and local readiness. Its atomic transition sets used=true. No safe transition resets used or revoked, including crash, restore, access loss or rotation. By induction on history length, the number of new effects is at most one (zero if initially consumed). Retry has no additional effect. No positive authorization is issued while authoritative state is unavailable. Rotation prevents future acceptance of this grant. This is a conditional mathematical invariant, not a proof of physical atomicity, crash durability or Bitcoin consensus.

**Information limitation.** Two histories are possible: snapshot of unused grant, then crash and loss of authority; or the identical snapshot, then consume, then crash and loss of authority. The observable backup, absent cache and inaccessible authority are identical, but true consumption differs. Any recovery rule relying only on that observation cannot distinguish the two. A deterministic rule accepting the old grant in both violates single-consumption safety in the consumed history; denying both sacrifices progress in the unused history. A randomized rule assigning positive acceptance probability to that observation cannot guarantee safety with probability one in the consumed history. Hence guaranteed safe authorization and guaranteed progress cannot both follow from that ambiguous evidence alone. This is a model-specific indistinguishability argument, not a general impossibility result for Bitcoin.

## Executed finite experiment

All nine actions over depth five, both initial consumed states; all nonempty prefixes checked against a separately formulated chronological history oracle (same authorship/assumptions). Four intentionally weakened variants checked: treating backup as authority, authorizing without accessible authority, reopening a grant on rotation, repeating effect on retry. Targeted rollback sequence and indistinguishable histories also checked.

- Length-five histories: 118098.
- Prefixes: 132858.
- Exact Boolean/integer checks: 797156; violations: 0.
- Four of four deliberately weakened variants detected; actual counts and first counterexamples in [result.json](result.json).
- Targeted rollback: safe model 1 abstract effect, stale-backup authority variant 2.
- Indistinguishability witness: identical local observation, differing authoritative consumption state.

The exact [experiment.js](experiment.js) function ran in an isolated ECMAScript tool, runtime version not exposed. Replay with `node experiment.js`; Node CLI was not executed in this session. Counts are enumeration counts, not real probabilities. No independent reproduction is claimed.

## What can we learn?

Backup integrity does not establish freshness or current authorization. Recovery requires authenticated authoritative continuity, not merely a valid historical snapshot. Missing authoritative state means safe refusal for this one-use model. Separate recovery of availability from authority and from external effect. Reuse this result in S1-08/09/19/20 and R3-15/16/18 without duplicate numbered credit. Open: actual persistence and anti-rollback mechanism, recovery of external effects, availability and liveness under authority loss, explicit new-grant/rotation protocol, typed verifier, authenticated state, actual Bitcoin reorganization and consensus semantics, independent review. No deployment, live assets, attack execution, security improvement or new license grant.
