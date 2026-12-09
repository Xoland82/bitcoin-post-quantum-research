# Bitcoin post-quantum authorization: common binding dependencies

Research note 02 | 2026-12-09 | Abstract research, not a BIP or implementation

## Scope and theorem

Let X be a set of semantic authorization intents and E(x) the authorized equivalence class of x. Let g be a shared representation, and let every component authenticate only h_i(g(x)) (fixed context and keys). If g(x)=g(y), every downstream representation is equal. Thus, if y is outside E(x), no number of such downstream components can establish complete semantic binding by themselves. This follows by substitution, not by a cryptographic attack or an assumption that collisions in any real hash function are easy to find.

For ideal component maps f_i, a joint check distinguishes unauthorized intent pairs exactly when the intersection of their equality relations excludes such pairs. If either component alone must preserve authorization, each equality relation must exclude those pairs. For real cryptography the analogous requirement is computational and must be justified by security reductions, not literal injectivity of a fixed-length digest over arbitrary messages. Common commitment, canonical encoding, transaction semantics and consensus enforcement remain separate proof obligations. Domain separation applied after an information-losing common transformation cannot recover discarded information. Additional independently authenticated context may change the premise and must be modeled explicitly.

## Finite reproducible check

Four distinct abstract intents. Enumerate 256 common maps into four symbols, and for each map all 256 ordered pairs of downstream binary maps. Verify the pairwise equality relation against joint tuple cardinality. Of 65,536 triples, 576 jointly distinguish all four intents. Among the 232 noninjective common maps, none of their 59,392 downstream combinations repairs the ambiguity. Separately enumerate 65,536 ordered pairs of direct four-symbol maps: 43,680 jointly distinguish all intents and 576 do so with either component alone. The shared-factor and direct-map experiments use different codomains; the counts are not comparative security scores. All assertions passed; identical replay using Python 3.13.5. See experiments/round12 and REPLAY.json. The two checks are same-author finite checks, not independent review.

## Bitcoin applicability

BIP 341 and BIP 342 describe SHA-256-based signature message hashing. RFC 9958 section 10.4 discusses external protocol-level prehash as a dependency for modern signatures, including ML-DSA and SLH-DSA. RFC 9955 distinguishes hybrid unforgeability, proof composition and other hybrid goals. These establish the relevance of the question, not a weakness in currently deployed Bitcoin, an attack on SHA-256, or a proposed change to consensus. A new scheme would need explicit output and script semantics, committed keys and policy, a correct binding reduction, resource limits, migration and recovery analysis. A different downstream hash family alone does not remove shared upstream obligations; multiple digests also do not automatically prove independence. No actual signatures, keys, wallets, network calls or consensus tests were used.

Sources consulted 2026-12-09:
- https://github.com/bitcoin/bips/blob/c1adae92e056679a24d0849d46a9909e5f3cbf93/bip-0341.mediawiki
- https://github.com/bitcoin/bips/blob/c1adae92e056679a24d0849d46a9909e5f3cbf93/bip-0342.mediawiki
- https://www.rfc-editor.org/rfc/rfc9958.html#section-10.4
- https://www.rfc-editor.org/rfc/rfc9955.html
- https://csrc.nist.gov/pubs/fips/204/final
- https://csrc.nist.gov/pubs/fips/205/final

No claim of novelty or solved Bitcoin post-quantum security. The result is a simple property of function composition applied to the authorization problem.
