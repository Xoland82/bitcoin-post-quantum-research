# C1-R3-03 — Canonical parser
2026-12-10 | Disposition: BOUNDED for the restricted syntactic language only. R3-02 remains PARTIAL; unrestricted encoder inverse is rejected.

## Question and sources
Do both inverses hold for immutable byte strings in R2-spec-candidate-1? Public baseline f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3; inspected main 95e049da2f5a54388ae489f3fbed2b183713249c. Complete recursive tree not truncated, only round-02 report present; read that report (blob fbb1bb195f3aebd0bcfcab312984926054d8d0a1). Roadmap, R2 README, check.py and SHA256SUMS blobs match baseline. Primary source check.py blob 5191252a21752da012e67c72d5e7915b11e84304; manifest declares SHA256 b0b59ea14a47368e022880f8e82019761bf90936194ee28c26248b302f7f4cb2, not recomputed for full file. No external standards audit needed for this byte grammar.

## Deductive argument
Domain D: integer selector 1..15, ordered tuple of four immutable bytes of lengths 1952,1952,48,48, distinct within each family. Language L: exactly 4024 bytes, magic PQL-R2 followed by 01, selector in range, exact four ordered headers and nonduplicate payloads. Encoder writes magic/selector at offsets 0..7, headers at 8,1964,3920,3972, payloads at 12,1968,3924,3976. Final offset 4024. For every x in D, all parser guards hold and fixed slices recover exactly each original field, so parse(encode(x))=x. Conversely for every y accepted by parse on immutable bytes, all nonpayload bytes are uniquely fixed by the guards and selector, all payload bytes are recovered by disjoint slices covering the remaining positions, and re-encoding restores every byte: encode(parse(y))=y. Hence bijection D to L and injectivity on D. This is a manual proof, not machine checked. No assumption of cryptographic validity or commitment binding.

## Executed offline experiment
Python 3.13.5, standard library only. Command: python /tmp/r3parser/test.py; sha256sum /tmp/r3parser/test.py. Harness manually transcribed the exact encode/parse function bodies and constants from pinned source; not an import or full-file hash verification. No provider, subprocess from test, network, wallet or real keys. Synthetic tuple bytes([i])*SIZES[i] for i=0..3. For each selector 1..15, assert both inverses, reject every strict prefix (length 0..4023), every single appended octet 0..255, and both within-family duplicate cases (replace second key with first in each family separately). For selector 1 mutate every magic/header octet at the offsets above to every other octet, reject every out-of-range selector byte, and flip bit 7 at each of the four payload starts separately, expecting acceptance and exact re-encoding. Expected and observed counts:
- left inverse 15; right inverse 15
- strict prefix rejection 60360; one-byte trailing rejection 3840
- duplicate encoder acceptance followed by parser rejection 30
- magic/header single-byte mutation rejection 5865 (23*255)
- invalid selector rejection 241
- payload mutation acceptance with right inverse 4
Total 70370 counted successful expectations, no assertion failure observed. Not exhaustive over all payloads or all malformed inputs; universal typed-domain claim rests on the deductive argument. Fixture selector 1 SHA256 e8bf84a85d7990d38f349c399e5ee991c287be0615ffefdf7f6198eed2b40be6. Local harness SHA256 873282da4806ba77d16076a61baf355d32b31e4b339cc22498ae2d4bb9e26cad; harness not published, method above permits reconstruction but exact harness bytes unavailable publicly.

## Falsification and limits
Unrestricted encoder domain is larger than D: all 30 duplicate controls encode successfully and fail parse. Payload mutations accepted as expected, falsifying any interpretation of parser as integrity or key-validity verifier. Typed immutable bytes restriction is essential; arbitrary Python types and exception semantics not covered. No cryptographic signature test, independent implementation, consensus, formal checker, or improved Bitcoin security claim. No baseline repair, deployment or admission to 51–80.

## Next dependency
R3-04: all-policy signature matrix with qualified offline provider and fresh synthetic keys; separately verify component signatures and policy rejection. If provider unavailable, record blocker; do not infer signature validity from syntactic acceptance.
