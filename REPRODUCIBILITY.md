# Reproducibility register

2026-12-10 | Recorded evidence at 00920ebc844b4512c3bee81f836066bd3116496e. Independent reproduction remains unestablished.

| Artifact | Recorded method | Available / missing |
|---|---|---|
| [Revision 2](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3/c1-pql-validation-r2) | Python 3.13.5 / OpenSSL 3.5.5, synthetic keys, 3 same-author summary replays | source, JSON and manifest; raw vectors not required for summary comparison |
| [R3-03](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-03/README.md) | restricted parser proof and transcribed harness | exact harness bytes absent; reported run not exact replayable |
| [R3-04–06](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/morning-20261210) | seven partitioned invocations, pinned fixture, Python/OpenSSL | source, JSON, manifest; raw signatures not retained; initial timeouts excluded |
| [R3-07](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-07/README.md) | finite JS snippet | snippet in report; runtime version absent |
| [R3-08–09](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/00920ebc844b4512c3bee81f836066bd3116496e/c1-pql-r3/round-09/README.md) | manual reasoning/source comparison | no executed crypto or formal proof checker |
| [R3-10](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/a75095c2fe9eb6b34cee1b1a02d153832011207a/c1-pql-r3/round-10) | finite ECMAScript model | source and JSON; runtime version absent; same-author checks |

Reproduction is voluntary, offline, after source inspection, using already available qualified tools. No real assets or external targets. Follow the original version-specific instructions. A successful integrity check is not execution or proof of correctness. A differing result is evidence to investigate, not to discard.

## S1 executable replay (2026-12-10)

Review the two pinned synthetic scripts before running. On an already available Node runtime from the repository root, run `node tools/check-s1-replay.cjs`. This check binds the exact source and archived JSON blobs for [S1-01](c1-pql-s1/round-01/README.md) and [S1-02](c1-pql-s1/round-02/README.md), compares all parsed result fields and reports runtime and SHA-256. Run offline where possible; the checker itself does not enforce network isolation. See [scope and limitations](research-paper/BRP-03-REPRODUCIBILITY-AND-PUBLICATION-REVIEW-20261210.md). CI replay is not independent replication. Historical integrity manifests remain unchanged.
