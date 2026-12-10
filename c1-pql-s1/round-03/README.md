# C1-S1-03 — Bounded atomic consumption and revocation model

2026-12-10 | BOUNDED FINITE VALIDATION | baseline `5cf105cb5247d3787b818d5495748af5e3e98340`. Extends [S1-01](../round-01/README.md) and [S1-02](../round-02/README.md); one numbered S1 round only, not a deployed Bitcoin change.

## Problem and model

A trusted one-use grant is bound to one exact synthetic request at epoch zero. A valid retry of the same request has zero additional effect. Two or three contenders each prepare then commit; all order-preserving interleavings are enumerated, with either no revocation or one epoch-changing revocation at any point. The initial grant may already be consumed. Each contender is one of: matching trusted-verifier result, invalid verifier, wrong request, stale version. Authentication, unique grant/state identity, trustworthy verifier and atomic state transition are premises, not supplied by the witness. A preparation does not authorize later execution; a commit rechecks the current epoch, request, verifier and consumed state atomically. Revocation does not create a replacement grant.

Safety: effects<=1, and an initially consumed grant cannot create a new effect. Proof in this model: the only positive-effect transition has precondition unused, current epoch and matching admitted request; it atomically sets used. No transition resets used. By induction on any finite history the effect counter cannot increase twice. A retry or denial is not a new effect. Revocation permanently prevents further acceptance in this one-epoch model.

Conditional progress: if initially unused and a matching commit occurs before revocation, exactly one effect occurs. This follows from the first such commit being enabled unless an earlier matching commit already consumed the grant. This is not a guarantee of scheduling fairness, distributed liveness, crash durability or actual Bitcoin consensus.

## Experiment

Compare explicit state machine against a separate prefix-history oracle that determines authorization from the earliest admissible commit and prior revocation, not from candidate outputs. Same authorship and assumptions. Enumerate all permitted schedules, all four request kinds for each contender, both initial states and both revocation modes. Five deliberately weakened local variants are evaluated across full histories; no live system, real key, transaction or target is involved.

- Histories: 93312.
- Integer/Boolean checks: 373258; violations: 0.
- Conditional progress-eligible histories: 12104; observed exactly one effect: 12104.
- Deliberate defects detected: 5/5.
- Full first counterexamples and counts: [result.json](result.json).

The exact [experiment.js](experiment.js) function ran in the isolated ECMAScript tool, runtime version not exposed. Replay offline with `node experiment.js`. Node CLI was not executed in this session. Counts are enumeration counts, not real-world frequencies.

## What can we learn?

An availability or verifier success observation alone is insufficient to establish a new authorization or effect. Bind the decisive transition to current authoritative state, ensure idempotent retry, and keep safety as a mandatory condition distinct from progress. Reuse this abstract invariant in S1-04 (rollback/recovery), S1-08/09 (composition/proof) and R3-15/16/18; no duplicate numbered result. Remaining obligations: actual atomicity implementation, authenticated state, typed verifier, persistence, crash/rollback, concurrent distributed semantics, consensus compatibility, independent replication. No cryptographic security, production effect, peer review or rights grant is claimed.
