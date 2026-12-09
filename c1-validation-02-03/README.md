# C1 validation rounds 02–03: full opening and offline hybrid verifier

2026-12-09 | Bounded laboratory evidence; not Bitcoin consensus or a production verifier.

## Executed experiment

Python 3.13.5 and OpenSSL 3.5.5 default provider. Four fresh temporary keys per run, two ML-DSA-65 and two SLH-DSA-SHA2-192s. Reuse the round 22 4027-byte policy record for all-cross mode only, and the C1 research-only tagged tree construction with all four permitted pairs and the full 96-byte inner policy digest. Decode the supplied opening independently of the encoder, rebuild the root, compare with the supplied reference, reconstruct the selected public keys from parsed bytes and fixed SPKI DER headers, and verify both actual signatures. The message binds the supplied root, selected pair and a length-framed synthetic intent. The reference root is generated in the same fixture and assumed authentic; it is not a ledger observation. The message is not a full transaction record. No actual Bitcoin scripts, leaf version, node, network, existing keys or funds are used. No FIPS validation or secure erasure established. Unexpected provider errors abort the experiment rather than authorize acceptance.

Two complete runs with fresh keys produced byte-identical result summaries, not identical cryptographic vectors. 4056 assertions per run: one opening roundtrip, four valid hybrid pairs, four each of six negative cases (changed intent, root, opening, missing signature, swapped signatures, other path), and 4027 strict-prefix opening rejections. Zero assertion mismatch. Negative cases are bounded fixtures, not a proof of collision resistance, malformed-input robustness, signer intent or computational security. Swapped signatures fail the size guard; other path changes one slot; changed opening checks one last-byte mutation. No independent implementation or reviewer. The reference comparison and tree construction rely on the same research code. All-path protection still requires authenticated construction and actual consensus enforcement. The provider interface and full-message binding must be reconciled with previous transaction semantics before a protocol claim.

Reproduce with Python 3.13.5 and OpenSSL 3.5.5 supporting both algorithms: run python check.py, compare stdout with result.json and verify SHA256SUMS. No private keys or signatures are published.

## Source and next gate

BIP 360 at pinned revision c1adae92e056679a24d0849d46a9909e5f3cbf93 and BIP 341: https://github.com/bitcoin/bips/blob/c1adae92e056679a24d0849d46a9909e5f3cbf93/bip-0360.mediawiki and https://bitcoin.org/bip/341/ . Scoped search excerpts 2026-12-09 also at https://bitcoin.org/bip/360/ ; future leaf rules require explicit enforcement and the draft is not activation evidence. Previous NIST and OpenSSL source ledger in validation-23-50 remains applicable as scoped historical evidence; no new normative audit.

Next bind a complete transaction and authenticated current prevout, define commitment games, and resolve consensus/resource and independent review gates. C1-02 and C1-03 are bounded, not closed. No admission to 51–80, deployment or claim of improved Bitcoin security.
