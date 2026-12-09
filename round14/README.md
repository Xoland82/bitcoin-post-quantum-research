# Bitcoin research round 14: canonical authorization records

2026-12-09 | Research note 04 | [Research issue #1](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/1)

## Scope

Continue rounds 10–13 with a restrictive synthetic one-input, one-or-two-output intent model, two fixed algorithm slots, exact equality of typed intents, and an externally supplied reference context. Not a BIP, actual Bitcoin wire format, consensus implementation, cryptographic primitive or proposed activation. The chosen restriction is for research only; existing Bitcoin sighash flexibility is intentional.

## Semantic and encoding obligations

An intent contains chain context, rule epoch, synthetic outpoint, prior value, ordered key tokens assigned to two fixed algorithm slots, sequence, ordered destination/value pairs and locktime. Tokens are arbitrary short synthetic bytes, not real keys, scripts or addresses. Amounts and integers use toy bounds, not Bitcoin limits. The format uses a fixed domain/version prefix, explicit token lengths, fixed-width integers, fixed slot tags and output count, and checks complete consumption and re-encoding. Its typed-tuple grammar has a unique decoding: by following each fixed-width or explicitly framed field, the decoder recovers its original value and the next boundary; induction yields decode(encode(x))=x on valid typed records. Consequently encode(x)=encode(y) implies x=y on that domain. For a finite or arbitrary authorized set of such intents, an ideal check authenticating this full encoding alone meets the round 13 history-closure condition. Real signatures and shared prehash/commitments require separate computational reductions. This is elementary serialization reasoning, not a novelty claim or a machine-checked general proof.

A valid encoding is not authorization. The independently supplied reference context must agree on chain, epoch, outpoint, value and ordered key slots. The toy equality check does not authenticate that reference, prove wallet intent, establish UTXO availability or enforce consensus. An actual future output needs a commitment to the complete policy including recovery paths and algorithm parameters, authenticated prevout resolution, signer validation, exact freshness semantics, version handling and resource constraints. No such output construction is established here. No actual signatures, keys, live network, funds or Bitcoin runtime used.

## Executed finite model

Python 3.13.5 standard library, assertions enabled. Exhaustive product of selected field alternatives: 384 intents and distinct encodings, 384 round trips, 13,120 strict-prefix truncations and 768 trailing-byte cases rejected. 147,456 ordered context comparisons and 147,456 encoding-equality comparisons; eight invalid semantic fixtures rejected. No assertion mismatch; second run byte-identical. Unframed-token ambiguity and its length-framed counterpart are synthetic controls, not a reported vulnerability. Context test uses the same specified tuple projection, so it is a consistency check, not an independent context oracle. Malformed input coverage is bounded to these fixtures; no fuzzing, independent replication, parser audit, or all-input robustness claim. Run python check.py, compare stdout with result.json and verify SHA256SUMS. Source and result integrity do not establish security.

## Source and applicability ledger

Scoped source reads 2026-12-09:
- https://bips.dev/340/ (Schnorr signature specification, deployed).
- https://bips.dev/341/ (Taproot and signature message semantics, deployed; intentional differences among hash types).
- https://bips.dev/174/ (PSBT format, minimal key-type encoding and unique map keys; signer checks and roles).
- https://developer.bitcoin.org/reference/transactions.html (explanatory reference, not normative).
- https://www.rfc-editor.org/rfc/rfc9955.html (informational hybrid signature properties).

No new pinned source audit or Bitcoin Core execution in this round. Earlier version-specific sources in the collection remain historical scoped evidence. Next: specify actual output-policy commitment and validated prevout/transaction semantics for a future cohort, including all recovery paths; establish a binding/freshness reduction under explicit adversary assumptions and test independent parser agreement before any consensus integration. No demonstrated improvement in Bitcoin security or independent validation. The earlier publication snapshots remain intact.
