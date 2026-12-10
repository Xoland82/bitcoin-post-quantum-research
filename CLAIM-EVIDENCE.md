# Claim–evidence register

2026-12-10 | Baseline `00920ebc844b4512c3bee81f836066bd3116496e`. Selected R2 and R3 evidence; not an exhaustive audit. Counts are recorded historical results unless fresh replay is explicitly stated. See the [machine-readable snapshot](RESEARCH-EVIDENCE.json).

| ID | Recorded disposition | Finding / report | Remaining limits |
|---|---|---|---|
| R2 | BOUNDED | [6,271 reported checks per run; three same-author runs](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-validation-r2/README.md) | No full security proof, authenticated ledger or independent replay |
| R3-01 | BOUNDED | [Historical same-author replay recorded in roadmap](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/C1-PQL-R3-ROADMAP.md) | Not repeated for this audit |
| R3-02 | PARTIAL | [Typed grammar candidate; encoder/parser mismatch](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-02/README.md) | Manual source inspection; no fresh executable test |
| R3-03 | BOUNDED | [Restricted-domain inverse; 70,370 reported expectations](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-03/README.md) | Exact transcribed harness not publicly retained |
| R3-04 | BOUNDED | [60 reported pair cases, 200 expectations](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-04/README.md) | Fresh keys per shard; synthetic state |
| R3-05 | BOUNDED/PARTIAL | [80 reported checks; 24 substituted contexts rejected](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-05/README.md) | Guard rejection not general algorithm-confusion proof |
| R3-06 | BOUNDED/PARTIAL | [11,726 reported checks; finite tree comparisons](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-06/README.md) | Not collision-resistance or full-output proof |
| R3-07 | BOUNDED/CONDITIONAL | [Membership-only sufficiency rejected in finite abstract model](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-07/README.md) | Not a Bitcoin exploit or independent oracle |
| R3-08 | CONDITIONAL | [Structural commitment implication; syntactic injectivity rejected](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-08/README.md) | No quantitative protocol bound |
| R3-09 | CONDITIONAL | [Classical signing-interface quantum adversary game](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-09/README.md) | No component proof audit |
| R3-10 | CONDITIONAL/BOUNDED | [Freshness condition and 19,200 finite model comparisons](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-10/README.md) | No crypto experiment, formal checker or independent reproduction |

No complete cryptographic proof, independent reproduction, machine-checked refinement, actual Bitcoin consensus validation or deployed security improvement established. A published report is not a passed gate. Earlier artifacts remain unchanged.
