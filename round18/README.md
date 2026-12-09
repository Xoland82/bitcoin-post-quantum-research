# Bitcoin research round 18: migration coverage and conditional finality

2026-12-09 | Research note 08 | [Research issue #1](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/1)

## Scope and coverage bounds

Fix a nonempty cohort C at an authenticated reference view, a disjoint exhaustive partition into evidenced migrated M, evidenced residual R and unknown U, and positive fixed weights w_i with W=sum(w_i)>0. Migration here means observed compliance with an explicitly specified target policy at that view, not permanent inclusion or proven cryptographic security. Under sound classification and complete fixed cohort membership, the true migrated fraction lies in [w(M)/W, 1-w(R)/W]. Bounds are tight in the unconstrained completion model: all unknowns may be residual or migrated. Additional verified constraints could narrow the interval. Use unit weights for count and value weights for amount; they answer different questions. Do not equate absence from the UTXO set with successful migration: lineage, spending, fees, splits, merges and burns must be reconciled, with an explicit conservation and cohort accounting rule. Unknown cohort denominator or inconsistent observations invalidate these numerical bounds. No actual Bitcoin cohort or snapshot acquired.

## Conditional finality and correlated events

Let F_j denote loss of a required migration effect within an explicitly specified future horizon under a stated probability model, conditioned on evidence E. If a valid conditional upper bound q_j exists for each event, P(union F_j | E) <= min(1,sum q_j) by the union bound, without independence. The joint success probability is at least max(0,1-sum q_j). The same event must not be confused with several independent events merely because it affects several outputs. Group only when event identity or an encompassing loss event is established. Unknown probability bounds do not establish small risk. Conditional bounds require the same conditioning, horizon and admitted model; no empirical Bitcoin probabilities, absolute finality or quantum-compromise forecast supplied. A common-prefix theorem is model-dependent, and finite-horizon inclusion does not establish permanent effect. Identical marginals need not determine joint risk: in four equiprobable toy worlds, three events each with probability 1/4 have union probability 1/4 if identical and 3/4 if disjoint.

## Executed finite checks

Python 3.13.5 standard library, assertions enabled. Four fixed entries with weights 1,2,4,8; 81 three-status patterns, 256 compatible completion cases, 162 count/value interval checks against exhaustive completion minima and maxima. Example MMMU: verified count coverage 3/4, value coverage 7/15; possible upper bounds both 100%. A deliberately conservative illustrative retirement gate requires complete lower-bound coverage AND supplied finality, recovery and authority predicates. All 648 combinations checked; one accepted and no false accepts against the same-author completion specification. This is not a necessary universal Bitcoin retirement rule, nor independent verification of the supplied predicates. Separate 4,096 ordered triples of events over four equiprobable worlds: elementary union bound valid in every case, strict in 1,520 and equal in 2,576. All assertions passed, replay byte-identical. Counts are enumeration counts, not real-world frequencies; no actual cryptography, chain queries, keys, wallets, funds or Bitcoin runtime. Run python check.py, compare stdout with result.json and verify SHA256SUMS.

## Primary sources and limitations

Scoped retrieval 2026-12-09:
- https://github.com/bitcoin/bips/blob/c1adae92e056679a24d0849d46a9909e5f3cbf93/bip-0361.mediawiki (pinned draft, blob 32d33588922651b2d2708a517e5655b1cdf729c0; proposed phased sunset and unresolved rescue coverage; no activation evidence).
- https://bitcoincore.org/en/doc/26.0.0/rpc/blockchain/gettxoutsetinfo/ (versioned RPC documentation, UTXO-set statistics not per-output PQ assurance).
- https://doi.org/10.1007/978-3-662-46803-6_10 (Backbone, conditional common prefix).
- https://link.springer.com/article/10.1007/s00145-024-09493-7 (composable ledger, explicit network and adversary assumptions).
- https://doi.org/10.6028/NIST.CSWP.39-upd1 (crypto agility, updated publication).
Scoped excerpts and pinned BIP inspection, not complete paper review or independent replication. Standard interval and union-bound reasoning, no novelty or security improvement claim. The actual retirement decision must also address consensus adoption, legitimate recovery, authorization, value conservation, enforceable policy and cryptographic reductions. Next: define a conservation-aware migration lineage and test split/merge accounting with coherent evidence; establish a justified event model and independent review before any practical recommendation. Earlier publication snapshots remain intact.
