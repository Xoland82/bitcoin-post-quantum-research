# Bitcoin research round 16: consensus view transitions and authorization revalidation

2026-12-09 | Research note 06 | [Research issue #1](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/1)

## Scope and analytical condition

Continue round 15 by separating historical authorization, current admissibility and observed inclusion. For an intent x and coherent trusted reference view v, define A(x) as historical authorization and C(x,v) as the conjunction of all currently required contextual predicates. An admissibility decision at v requires A(x) AND C(x,v), with authorization itself revalidated if its validity or scope depends on v. Observed inclusion is a separate view-indexed claim, not a consequence of admissibility.

A decision cached at v0 can be reused at v1 only when its required validity is preserved (for exact decision reuse, the complete decision predicate must agree). A sufficient proof obligation is equality of all relevant authenticated dependencies and rule semantics; this is not necessary in every case. If reuse cannot be justified, obtain a coherent current view and recompute. A snapshot check is not atomic execution or assurance of future inclusion. Real chain-state provenance, transitions between checks, coherent acquisition, rollback and rule activation require separate verification.

## Executed finite checks

Python 3.13.5 standard library, assertions enabled. 96 synthetic states: two coarse tip labels, three coin-status values, and four binary contextual flags (amount match, policy match, rule admissibility, maturity). Historical authorization is held fixed and assumed valid. All 9,216 ordered state pairs are examined, including 192 with valid origin. They are an unconstrained product, not an actual Bitcoin chain-transition graph. Coarse tip labels are intentionally not real block hashes or complete snapshot identifiers. Compare three strategies with an explicit tuple-equality predicate at the destination:

| Strategy | False accept | False reject |
|---|---:|---:|
| Unconditional cached decision | 188 | 188 |
| Cache when coarse tip label agrees, otherwise revalidate | 94 | 94 |
| Revalidate all modeled predicates | 0 | 0 |

All strategies accept 192 pairs; equal totals conceal different decisions. These are counts of synthetic cases, not failure probabilities or Bitcoin vulnerabilities. The ideal fresh revalidation and reference predicate express the same toy semantics; this is an internal consistency check, not an independent oracle. The zero mismatch field denotes assertion consistency, not zero errors in the deliberately deficient cache strategies.

A mixed-view control combines observations from two individually inadmissible views and passes the toy predicate. This demonstrates the need for coherent snapshots within the model, not an observed Bitcoin flaw. A separate illustrative sequence shows that historical inclusion need not imply current inclusion; it is a fixture, not a simulated reorganization. All assertions passed and second execution produced byte-identical JSON. Run python check.py, compare output with result.json and verify SHA256SUMS.

## Primary sources and limitations

Scoped retrieval on 2026-12-09:
- https://github.com/bitcoin/bitcoin/blob/f0de87f040621468b956f01f526a43a010310501/src/validation.cpp (blob c85a3af7303f787c4fdcd9212a4a3e1514fc3885, inspected MaybeUpdateMempoolForReorg: re-admission, finality/maturity and sequence-lock revalidation under locks).
- https://bips.dev/68/ and https://bips.dev/112/ (relative locktime and CHECKSEQUENCEVERIFY).
- https://bips.dev/113/ (median time past).
- https://developer.bitcoin.org/reference/rpc/gettxout.html (bestblock and confirmation fields; explanatory RPC documentation).
- https://developer.bitcoin.org/reference/rpc/listsinceblock.html (reorganization-related reporting).

Bitcoin Core already addresses relevant reorganization validation. This research does not claim that existing Bitcoin implements the deficient cache strategies. No full call graph audit, real chain transitions, actual signatures, keys, wallets, network calls, Bitcoin runtime, cryptographic reduction or independent replication. No demonstrated security improvement, deployment recommendation or new primitive. Next: specify a constrained transition graph including current membership, rollback, policy activation and migration effects, with explicit provenance and authorization revalidation. Earlier publication snapshots remain intact.
