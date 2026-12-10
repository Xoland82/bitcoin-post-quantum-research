# R3-10 — additive finite-model recheck (2026-12-10)

**Disposition: BOUNDED RECHECK / COMMON AUTHORSHIP.** This is a supplementary reproduction, not a new numbered research round, independent scientific replication or Bitcoin security result.

## Provenance and method

Original baseline: [b50d71c](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/b50d71cad24c037a1b9c92838671b2593be13dcd/c1-pql-r3/round-10). Original result blob: `7ac005a01ae4165c3ed34d458996d674a4d5b17a`. Previous arithmetic/set recheck was documented on the public review branch at [de7a234](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/de7a234da4ec60999136676223f32e8da204e308/research-paper/brp-02/R3-10-RECHECK.json). This addendum supplies executable source for a new recheck using explicit sets and arithmetic membership, compared field-by-field with the original archived bit-mask result.

The exact enumeration function in [recheck.js](recheck.js) was executed in an isolated ECMAScript tool runtime on 2026-12-10; runtime version not exposed. The stdout wrapper for standalone reproduction is supplied but Node was not executed in this check. To reproduce locally in an isolated environment, run `node recheck.js` and compare JSON fields with [result.json](result.json) and the original result. No installation or external system access is required by this script.

## Observed results

| Quantity | Observed |
|---|---:|
| Nonempty policy selections | 15 |
| Policy/corruption/history contexts | 3840 |
| Path comparisons | 15360 |
| Selected edge instances | 8192 |
| With a fresh uncorrupted slot | 3584 |
| Without a fresh uncorrupted slot | 4608 |
| History cases lacking fresh slot despite incomplete corruption | 2560 |
| Contexts satisfying all selected edges | 1041 |
| Context comparisons | 3840 |
| Mismatches | 0 |

Every archived result field matched. The finite comparison oracles share the underlying mathematical semantics and AI-assisted research context; zero mismatches do not establish completeness beyond the enumerated domain.

## Defensive solution direction and unresolved obligations

Signature validity and authorization-history semantics are separate. A future defensive policy needs authenticated transcript/context binding, legitimate-history semantics and enforcement of every enabled path. The original R3-10 conditional argument depends on its stated shared protocol and simulation premises. This check is not a new cryptographic reduction, a signature experiment, a practical attack, an implementation, a protocol proposal or evidence of improved deployed Bitcoin security. The S1 authorization-history solution remains a separate research task; no gate is released. No license grant or formal release is made by this documentation addendum.
