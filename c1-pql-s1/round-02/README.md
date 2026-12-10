# C1-S1-02 — Bounded state identity and scope binding

2026-12-10 | BOUNDED FINITE VALIDATION | source snapshot `0d9acf40f00ea52c5fff52e743f3f6b63592e5bf`.

## Question and relationship

Refine the assumed identity equality in [S1-01](../round-01/README.md) according to the [S1 roadmap](../../C1-PQL-S1-ROADMAP.md). A synthetic grant binds context, version, scope and request. Admission requires exactly one current trusted record for the presented context, matching current version and scope, an exact grant tuple, and a separately supplied trusted verifier result of Boolean true. Ambiguity is rejected even when duplicate records are identical.

## Trust boundaries and method

Current records and grant are assumed to come from an authenticated authoritative state and issuance process; the Boolean verifier input is assumed to come from a trusted verifier, not from a witness. This experiment does not authenticate those inputs. The presented query is untrusted. Fields are restricted to two values each; exact object shape, primitive values and missing fields are checked in the declared JSON-like object domain. No parser, canonical wire encoding, cryptographic signature, actual Bitcoin state, atomic consume operation, time, persistence or revocation is implemented. No claim about arbitrary JavaScript objects, accessors or hostile runtime inputs. No network or real funds.

The candidate uses direct comparisons. The reference constructs a finite permitted relation from the trusted view and grant independently of candidate output; it shares domain validation and mathematical assumptions, with common authorship. Enumerate empty, single, distinct-context dual and duplicate/conflicting same-context views; compare every grant and request tuple and verifier state. Fourteen separate malformed/ambiguous cases are tested. Eight deliberately weakened local predicates are tested against the same finite reference; counts are not real-world frequencies.

## Observed result

The exact experiment function was executed in the isolated ECMAScript tool runtime; version unavailable. The Node wrapper was not executed in this session. Replay offline with `node experiment.js`, compare [result.json](result.json). [Source](experiment.js) and actual output are preserved.

- 57 view cases, 16 grant tuples, 16 query tuples, two verifier states.
- 29184 comparisons; 80 admitted, 29104 denied; 0 oracle mismatches.
- 14 of 14 malformed/ambiguous controls denied.
- 8 of 8 deliberate weakened predicates detected; per-mutant counts and first counterexamples in JSON.

The supported conclusion is restricted to this finite relation. It provides a candidate admission predicate for S1-01, not a proven integrated implementation. In particular S1-03 must address competing consumption, S1-04 state rollback and S1-05 actual typed verifier evidence. S1-06 must address canonical transcript encoding. No cryptographic security, independent reproduction, novelty, production deployment or real Bitcoin effect established. No new license grant; existing S1-01 scope untouched.
