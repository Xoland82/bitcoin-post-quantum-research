# C1-S1-06 — Canonical abstract context transcript

2026-12-14 | **BOUNDED FINITE LAB VALIDATION** | public Bitcoin-only defensive research | acquisition HEAD `2d71e2b12e4b888cfb7bda45a72ff0c3a31730e0`.

## Question and baseline

The [S1 roadmap](../../C1-PQL-S1-ROADMAP.md) requires a versioned abstract transcript, a separate encoding oracle, ambiguity refusal, and cross-context substitutions. [S1-02](../round-02/README.md) assumes exact identity equality without defining bytes. [S1-05](../round-05/README.md) requires trusted typed verifier provenance. [R3-10](../../c1-pql-r3/round-10/README.md) distinguishes previous legitimate signatures on precisely the same transcript from fresh-message forgery. Those prior results are *not* independently reproduced here. The [QTR](../../research-paper/QUANTUM-THREAT-SOURCE-REVIEW-20261210.md), [QRI](../../research-paper/QRI-RESEARCH-REQUESTS-20261210.md) and [source register](../../RESEARCH-SOURCES.md) were checked at the acquisition revision; no external paper's experimental results are claimed.

## Candidate semantics and limitations

Define `ASCII("CTX1") || L(domain)||domain || L(context)||context || L(scope)||scope || L(request)||request`, with exactly one unsigned octet per byte length and UTF-8 encoded fields in fixed order. The finite allowed values are: domain `grant/verify`, context `alpha/beta`, scope `read/spend`, request `req0/req1`. Record shape, exact consumption, byte lengths 1..32, UTF-8 round-trip and enum membership are checked. Inputs outside the sixteen-record declared domain are refused. This is a **synthetic, abstract research grammar**, not a Bitcoin wire format, consensus implementation, cryptographic signature scheme or general Unicode canonicalization specification.

Within the finite admitted domain, fixed field order, explicit lengths and distinct enumerated strings imply injectivity. This is a manual argument plus exhaustive finite test, not a generalized formal or cryptographic proof. Serialization alone cannot authenticate the writer, bind a signature, decide current authority or stop a different *valid* context from being supplied.

## Actually executed offline experiment

The exact [`repro.js`](repro.js) was executed locally with `node /mnt/data/s1-06/repro.js | tee /mnt/data/s1-06/repro-result.json` using Node.js `v22.16.0`; [actual output](repro-result.json). The script itself throws on a discrepancy.

The candidate uses procedural encode/decode. A separately formulated finite oracle enumerates sixteen expected hex codewords from the declared byte grammar. It has **common authorship and assumptions** with the candidate; this is not independent replication.

| Control | Expected | Observed |
|---|---:|---:|
| Canonical round trips | 16 | 16 |
| Malformed byte vectors (seven each) rejected | 112 | 112 |
| Context substitutions yield different valid transcripts | 16 | 16 |
| Reference discrepancies | 0 | 0 |

Seven negative cases per valid transcript: wrong version, appended byte, truncated payload, zero length, excessive declared length, altered declared length, invalid UTF-8 byte. A cross-context substitution remains valid in its *own* identity and is rejected as the *original* only by a separate contextual equality/authorization check. No real signature, key, wallet, live Bitcoin network, asset, target or cryptanalytic attack was used.

Actual SHA-256 checksums recorded using `sha256sum`:
- `repro.js`: `9911aa7be02c0433c5cca3ea3e03d668aff52f418feb99fb891d57f9d57014f9`
- `repro-result.json`: `47adab5a34437fbce01376d242df7eeb084aee9145365b1edf64af30b0bfff6a`

Replay: `node repro.js > repro-result-replay.json && sha256sum repro.js repro-result-replay.json`. Node version and JSON output are pinned; byte-identical replay in a second independent environment was **not observed**.

## Determination and learning

**BOUNDED FINITE LAB VALIDATION:** the finite grammar, 16 round trips, 112 negative vectors, and 16 context substitutions agreed with the separately enumerated oracle. **UNKNOWN/NOT DEMONSTRATED:** hostile JavaScript object/accessor robustness, broader encoding domains, authenticated provenance, authorized context, signature verification, transcript/hash commitments, historical freshness, system integration, Bitcoin protocol compatibility, independent verification and actual security effect.

**Was können wir daraus lernen? / What can we learn from this?** A fixed-order, version-tagged, length-delimited transcript can make byte identity unambiguous in a specifically defined domain. An otherwise valid alternate-context message demonstrates that canonical encoding does *not* itself enforce authorization. Reuse this bounded candidate as the abstract byte-identity premise for S1-07 all-path checks and S1-08 integration, never as independent proof that the prerequisites S1-03/04/05 have been met. **Falsification:** the seven malformed representations were rejected; broader byte inputs and competing parsers require further checks. **Next validation:** separately model intended-context comparison against trusted typed receipt and current authority, then apply R3-07 counterexamples across all permitted policy paths.

This synthetic work was developed with AI assistance, and its candidate and oracle have common authorship. No production security improvement, new Bitcoin consensus, independent replication, release, DOI, license grant or 51–80 gate authorization is asserted.
