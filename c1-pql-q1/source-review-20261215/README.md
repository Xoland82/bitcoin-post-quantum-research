# Q1 / S1 source-admission checkpoint — 15 December 2026

**PARTIAL EXTERNAL SOURCE REVIEW — NOT A COMPLETED RESEARCH ROUND.** Acquisition HEAD `13f8409c19c0666f0bedfd364cb88dcd716e307e`. AI-assisted literature synthesis; no new cryptographic experiment, independent replication, actual wallet, signature, key, funds or network operation. Public Bitcoin-only scope. This supplements the 12 December Q1 source review and QRI-01/02/06, not a new series or a duplicate experiment.

## New or newly admitted source observations

| Source and date | Source-supported observation | Scope and limitation | Existing research owner |
|---|---|---|---|
| [Hashcover, jamesob, 2026-12-11](https://delvingbitcoin.org/t/hashcover-safeguard-ecc-break-with-mimimal-change/3559/) | Proposes optional hash-based verification and P2MR with minimal protocol change; implementation and opcode semantics are still under discussion. | Author proposal, not activated consensus; exact draft revisions and proofs not acquired. | QRI-01, S1-16/17/27, R4 |
| [SHRINCS recovery subaccounts, sjors, 2026-12-14](https://delvingbitcoin.org/t/shrincs-subaccounts-for-stateful-signatures-after-a-seed-restore/3666) | Seed restoration does not by itself recover signing counters. Proposed separation of restored and newly established signer state, with a stateless fallback for earlier keys. | Draft design; no implementation or security proof independently inspected. Recovery availability and on-chain announcement assumptions remain open. | QRI-06, S1-04/17/19/20, R9 |
| [Deriving SHRINCS keys from BIP39, 21Fruits, 2026-12-12](https://delvingbitcoin.org/t/deriving-shrincs-keys-from-a-bip39-seed-phrase/3583) | Discusses deterministic derivation, state recovery, parameter identity and watch-only constraints; reports exploratory cross-language vectors for other schemes. | Author-reported results, not independently replayed; no derivation standard or security validation inferred. | QRI-02/06, S1-02/04/12/17 |
| [Recovering PSBT approval state, bruce-104, 2026-12-14](https://delvingbitcoin.org/t/recovering-psbt-approval-state-after-wallet-or-coordinator-loss/3676) | Reports a synthetic pair of histories with indistinguishable surviving evidence but different approval states. A transaction-content digest alone does not distinguish approval decisions or recover missing history. | External author report; exact code, data and independent replication not acquired. Not evidence of an existing wallet vulnerability. | S1-01/02/04/08, QRI-06, R9 |
| [Quality assurance in Bitcoin's post-quantum efforts, 2026-12-15](https://delvingbitcoin.org/t/quality-assurance-in-bitcoins-post-quantum-efforts/3709) | Advocates differential conformance testing and system-level assurance alongside cryptographic implementation. | Indexed original excerpt only; direct full retrieval failed. No claim of completed tests. | S1-23/24/25/28, R7/R8 |
| [Mikhaiel and Ghadafi, arXiv:2611.34229, submitted 2026-11-25](https://arxiv.org/abs/2611.34229) | Abstract describes 13 signature configurations and modeled blockchain resource costs; ledger storage and protocol constraints are important migration variables. | Newly admitted source, not a new December paper; abstract only; no full-text method or independent reproduction. | S1-18/22/27, R6/R7 |
| [NIST statement, 2026-12-03](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) | Reaffirms confidence in current PQC standards and urges accelerated migration. | Official policy statement; predates this review, not a new experiment or a guarantee for Bitcoin proposals. | Q1, S1-21, QRI-04 |

Sources acquired through web search on 2026-12-15, original-author indexed text or official abstract as specified above. Discussion posts are mutable; posting dates identify observed entries, not immutable source revisions. No claim of comprehensive literature coverage. Exact draft/implementation revisions and current numbered BIP status require further upstream verification. Direct retrieval of upstream BIP pull-request pages failed; do not treat them as accepted or activated. No full paper or PDF analysis performed. Third-party findings remain attributed to their authors.

## Reconciliation and learning

- S1-01 separates signature validity, grant and consumption. S1-04 already addresses rollback and loss of authority history; its trusted durable authority premise must not be silently promoted to actual wallet behavior. The external PSBT example reinforces the relevance of that premise, not independent validation of our model.
- S1-06 at the acquisition revision has 16 finite round trips, 112 malformed-case rejections and 16 distinct context substitutions. Canonical bytes are not evidence of present authorization. Preserve that boundary when composing S1-07/08.
- For recovery, distinguish recovered key material, authenticated signer identity, available history integrity, history freshness/completeness and current authorization. If histories cannot be distinguished under admitted evidence, the next model must retain uncertainty instead of treating a restored key or digest as sufficient authority.
- For migration, evaluate every permitted abstract path, recovery and availability separately; compare alternatives under common resource and assurance assumptions. Do not equate stateless fallback with automatic permission or cryptographic superiority.
- For QA, reuse S1-23/24/25 and require explicit negative controls, separately formulated oracle and scoped reproduction. No new experimental count is earned by this review.

## Next validation obligations (not executed)

1. Continue the existing S1-07 all-path policy task, then S1-08 only where prerequisites support composition. No additional numbered package created.
2. Within S1-17/20 and QRI-06, compare abstract recovered identity and history-completeness assumptions against a pinned SHRINCS recovery draft; retain unknowns and distinguish availability from authorization.
3. Within S1-18/22, reconcile benchmark methods, security targets, units, hardware and storage assumptions before comparisons; retain preprint status and avoid unsupported performance claims.
4. Seek exact source revisions and independent reproduction/critique through existing public research channels; no outreach performed here.

**Determination:** the sources add material research context and concrete validation obligations. They do not establish an original new C1-PQL solution, independently confirm our earlier results, demonstrate current quantum attacks, establish protocol compatibility or change the release/license/DOI gate. No ORCID work claimed for third-party publications or this partial source checkpoint.
