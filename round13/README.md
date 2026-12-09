# Bitcoin research round 13: authorization-history closure

2026-12-09 | Research note 03 | [Research issue #1](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/1)

## Question and scope

Refinement of the fixed-intent binding condition in round 10 and common-factor lemma in round 12. Joint injectivity of authenticated representations for one intent does not necessarily preserve the authorization semantics of an entire history. Study only finite abstract authorization semantics, with fixed committed keys and context, ideal surviving checks and freely combinable previously authorized projections. No claim about a current Bitcoin vulnerability or an implemented hybrid signature scheme.

## Analytical condition

Let X be the set of otherwise admissible semantic intents, A a subset of X containing all authorized intents (including any intentionally authorized equivalence classes), and B_c the binding map of surviving check c. A nonempty set J of surviving checks is history-closed if the intersection over c in J of B_c^{-1}(B_c(A)) is contained in A. The reverse containment holds automatically in the ideal full-history model, so equality is equivalent. For arbitrary per-component histories H_c contained in A, the actual accepted set is the intersection of B_c^{-1}(B_c(H_c)); monotonicity bounds it by the full-history intersection. This bound is attained if all H_c=A is allowed. Hence the condition is necessary and sufficient for no extra acceptance over all independently selectable such histories. This is not a theorem for protocols that enforce a common session, state or correlated issuance history; those constraints must instead be modeled explicitly. It must hold for every admitted path and nonempty survivor set in the stated scope. Empty survivor sets, common enforcement loss, revocation, actual issuance availability and real forgery are separate obligations.

For exact intents, even a jointly injective pair of maps need not preserve an arbitrary authorization relation when histories contain more than one intent. This is a familiar relational closure/lossless-join phenomenon, not a new cryptographic primitive. Full individual semantic binding is a sufficient control when each surviving component is required to preserve every authorized intent set. Restricting the authorized equivalence relation or proving a sound common issuance constraint may also satisfy the condition.

## Executed finite check

Python 3.13.5 standard library, assertions enabled. Four exact intents, 16 binary-valued maps, 256 ordered map pairs, 16 authorization subsets including empty. 4,096 map-pair/authorization-set cases; 12,288 comparisons across three nonempty survivor subsets; 160,000 independent per-component history subset cases (256 times 5^4). Compared preimage construction and direct existential witness evaluation; checked containment and attainment of the worst-case closure. 24 jointly injective ordered pairs; 144 jointly injective pair/history cases nevertheless admit additional intents. 1,592 of all 4,096 cases have exact joint history closure. Zero assertion mismatches; second run byte-identical. Same-author checks sharing the model, not independent replication. Counts are enumeration counts, not probability estimates, attack rates or evidence of real Bitcoin flaws.

Run `python check.py > replay.json`, compare with result.json and verify SHA256SUMS. No new dependencies, keys, signatures, network requests or Bitcoin runtime in the experiment. Source and result hashes cover the executed files, not a proof of correctness.

## Bitcoin applicability and remaining proof obligations

BIP 341 intentionally supports several SIGHASH modes; BIP 174 specifies PSBT signer-side checks including acceptable hash type and prevout/script consistency. Intentional flexibility must not be relabeled as a vulnerability. A candidate future output must explicitly define the admissible transaction equivalence relation, canonical encoding, committed key tuple/algorithm policy, context and full set of enabled paths. An actual proof must connect every surviving check to a sufficient binding guarantee and prove the relevant freshness property over the complete authorized message history, not just a single reference intent. RFC 9955 separates hybrid unforgeability and proof composability; ordinary message unforgeability is not automatically application-level intent authorization. No concrete output encoding, consensus change, benchmark, implementation or cryptographic reduction demonstrated here. Next: specify one restrictive future-output cohort with full authorization semantics, verify serialization and policy binding, and obtain independent review before making any cryptographic or deployment claim.

Sources accessed 2026-12-09 (scoped sections and abstracts):
- https://www.rfc-editor.org/rfc/rfc9955.html (sections 1.3.2 and 5; informational).
- https://bips.dev/341/ (signature message and hash-type semantics).
- https://bips.dev/174/ (signer roles and checks).
- https://doi.org/10.1145/320557.320571 (Fagin, 1977, relational dependencies; abstract and indexed excerpt, not full proof review).
- Earlier public research notes 01–02 in this repository.

No claim of novelty, solved Bitcoin post-quantum security, or independent validation. The original rounds 01–12 collection remains unchanged. This round is an additive research snapshot with its own integrity manifest.
