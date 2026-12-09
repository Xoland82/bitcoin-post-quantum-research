# C1-L02–L07 — consolidated language validation, revision 1

2026-12-09 | Bounded laboratory evidence, not a Bitcoin VM or consensus implementation.

## L02: binding verified inputs

The fixture derives a 32-byte SHA-256 digest from a fixed domain, four-byte policy encoding and four length-framed DER public keys in fixed family slots. It signs a separate domain, this root, the selected pair and a length-framed synthetic intent. The verifier checks the selected pair against the committed selector, supplied root and supplied unspent flag, restricts the opening to the known generated lab keys, and verifies both actual signatures with OpenSSL. Verification bits are created locally only after successful checks; they are not supplied as witness Booleans. Unexpected provider errors abort. This is a new laboratory-only direct digest representation, not the C1 canonical Merkle tree, authenticated prevout resolver or complete transaction serializer. It does not replace those obligations. The root and availability flag are trusted inputs, not verified ledger data. No arbitrary key-opening parser, type-system proof, real transaction, consensus or runtime claim.

Four paths under selector 15 are accepted. Eight negative cases per path are rejected: altered intent, root, selector, spent flag, missing signature, other path, altered signature and reordered opening. A separate selector-1 fixture generates signatures for a disallowed pair and rejects it at the policy guard; these signatures are not independently verified in that negative case. This confirms the guard behavior, not a cryptographic theorem. No external keys, wallets, funds or network operation. Temporary keys are cleaned up on ordinary exit, not proven securely erased. No FIPS module validation established.

## L03: mathematics

For nonempty selected pair set S, P_S(v) = OR_(i,j in S) (a_i AND b_j). If P_S(v)=1, at least one A bit and one B bit is true. If v is a componentwise subset of w, each conjunction true in v is true in w; hence P_S(v)<=P_S(w). The proof is elementary and applies to this exact finite domain. If a pair is explicitly presented, its membership in S and both verified bits suffice. Existential acceptance over all possible pairs equals existence of a successful selected-pair witness under the same verification context; path-dependent message signatures must not be mixed across contexts. This argument is conditional on exact message, key, policy and reference binding. It is not a cryptographic reduction, proof-assistant artifact or implementation refinement. Lean and bitcoind were not found in the current environment; no installation attempted.

## L04: cross-language evaluation

Python reference and separately written C11 selector evaluator (same author) compared all 256 selector values and 16 evidence masks, including invalid selectors. The C program enumerates the domain; it is not a general bytecode parser or compiler. All 4,096 comparisons agree. 240 mandatory-family and 1,215 monotonicity checks pass. Two complete runs with freshly generated keys yield byte-identical JSON summaries (not identical keys or signatures). Python 3.13.5, GCC 14.2.0, OpenSSL 3.5.5 default provider. GCC compilation used -std=c11 -Wall -Wextra -Werror -O2. Total 5,588 assertions counted by the check helper per run, zero mismatches; additional structural assertions not included. No independent authorship, external review, general parser robustness or canonical bytecode refinement established.

## L05: cost and L06: integration

For a well-formed fixed selected pair, the laboratory checks at most two signatures; the generic Boolean evaluator has a finite four-pair domain. The signature payload is 3,309+16,224=19,533 bytes, excluding keys, policy, framing, transaction and all other data. This is not a complete witness weight or CPU budget. No actual cost benchmark or matched Miniscript/Simplicity performance comparison performed in this iteration. Unbounded input sizes and provider resource behavior have not been qualified for consensus use. BIP379 already provides structured Script composition and resource analysis; Simplicity provides formal finite computation semantics. C1-PQL is a restricted policy layer, not a demonstrated superior replacement. Prefer extending/reusing existing representations if future PQ verification primitives and semantics support them. Existing Script cannot acquire PQ validation merely by compiling a new notation. The prior 520-byte stack limit, future leaf semantics and activation gates remain unresolved; do not fund or deploy this fixture.

Scoped source retrieval 2026-12-09: https://bitcoin.org/bip/379/ ; https://docs.simplicity-lang.org/resources/faq/ ; https://docs.openssl.org/3.5/man1/openssl-pkeyutl/ ; https://docs.openssl.org/3.5/man7/EVP_PKEY-ML-DSA/ . Earlier pinned BIP360 and NIST source ledger remains historical scoped evidence. No comprehensive literature or standards audit.

## L07 and consolidated disposition

| Gate | Result |
|---|---|
| L02 verified evidence binding | BOUNDED: actual lab signature verification; full typed consensus boundary missing |
| L03 formal semantics | CONDITIONAL: elementary proof and bounded checks; proof assistant and refinement absent |
| L04 canonical bytecode and independent implementation | PARTIAL: second-language evaluator; no independent author or full compiler/parser |
| L05 resource semantics | PARTIAL: structural bounds and raw sizes; full measured costs absent |
| L06 Bitcoin integration | OPEN/BLOCKED: exact future rules and authorized qualified regtest environment missing |
| L07 independent validation | BLOCKED: no independently performed review or reproduction established |
| C1-13 overall security determination | INDETERMINATE |

C1-06–08 obtain partial supporting evidence only; C1-09–12 remain subject to existing gates. C1-02–05 do not become closed by this fixture. No admission to 51–80. No license grant, novelty claim, security improvement or deployment approval.

Next: reconcile the policy-selector commitment with the actual C1 tree and complete canonical transaction record, establish verified current prevout semantics, obtain qualified proof and node environments under separate authorization, and solicit independent review. Reject or revise if obligations fail.

Reproduction: in this directory verify SHA256SUMS, run python check.py with Python, GCC and OpenSSL versions above and compare stdout with result.json. The script compiles temporary C code and generates fresh lab-only keys. No key material published.
