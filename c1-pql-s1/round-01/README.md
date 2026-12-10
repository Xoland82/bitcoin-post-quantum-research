# C1-S1-01 — Bounded authorization-history reference model

2026-12-10 | BOUNDED LAB VALIDATED (finite abstract transition model only) | baseline `afde337b0a5e051ce724ac9ecfa0aea28f9edcbe`.

## Question
Can a synthetic one-use authorization grant distinguish verification validity, grant issuance, consumption and idempotent retry? This addresses the history distinction in [R3-10](../../c1-pql-r3/round-10/README.md) and [S1 roadmap](../../C1-PQL-S1-ROADMAP.md). No cryptographic primitive or actual Bitcoin consensus behavior is modeled.

## Model and assumptions
Two abstract contexts A/B; request identifiers 0/1 within each context; a trusted grant event, a trusted Boolean verification result, and an atomic sequential consume transition. Each context has at most one grant for the entire modeled lifetime. Reissuing an existing grant does not reset consumption. Invalid verification, absent grant and consumption under a different request identifier are denied. A valid retry of the same consumed context/request identifier returns IDEMPOTENT_RETRY with zero additional effect, not a fresh authorization. Context identity and request equality are assumed, not verified here; no revocation, renewal, persistence, concurrency, real signatures or network. Effects are abstract counters, not real transactions.

## Executed evidence
The exact function in [experiment.js](experiment.js) was executed in the isolated ECMAScript tool runtime (version not exposed). Replay using `node experiment.js` in an offline environment; Node was not executed in this session. Compare JSON with [result.json](result.json). The candidate uses explicit state; the separate history oracle derives prior issuance and consumption from admitted events. Both share authorship and assumptions, and the oracle uses candidate event outputs after comparing each step; not independent scientific replication. Enumerate all ten actions to depth four. Check output and effect on every prefix transition and single-consumption invariant. Four deliberate local transition defects are evaluated from the same reference states, not full mutated-history trajectories.

- 10000 length-four histories; 11110 prefix-transition comparisons.
- 0 violations across the checked output/effect and invariant conditions.
- Four of four deliberate defects detected: ignored validity, ignored grant, ignored consumption, repeat effect on retry. Actual counts and first counterexamples preserved in JSON.
- Outcome counts are enumeration counts, not real-world probabilities.

The bounded result supports the proposed distinction between validity, grant and effect. It does not prove a general cryptographic reduction, safety of real wallets, independence, liveness, arbitrary-length histories or Bitcoin protocol compatibility. S1-02 must specify authenticated context identity/version and request binding; S1-03 must address competing consumption, S1-04 rollback/recovery. The R3-11 obligation is only partly addressed and must reference this result without double-counting. No deployment, rights change or formal release. 
