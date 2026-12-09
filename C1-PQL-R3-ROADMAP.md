# C1-PQL R3 — thirty additional research rounds

2026-12-09 | Additive, bounded research program following Revision 2. Identifiers C1-R3-01 through C1-R3-30 are distinct from the existing C1-02–13, L01–07 and conditional 51–80 roadmaps. This does not open the conditional 51–80 extension or close any prior gate. Rounds may end in a negative result, blocked or indeterminate. No claimed improvement to deployed Bitcoin. No live funds, network transactions, external targets, installation, deployment or new consensus implementation without separate authorization.

Each round records pinned source revisions, hypotheses and scope, assumptions, method, test commands and versions where executed, artifact hashes, expected versus observed results, counterexamples, limitations, disposition and next dependency. Use primary sources, compare prior art, distinguish same-author replay from independent reproduction. Preserve historical evidence and additive revisions. Stop or revise when an invariant fails; do not promote status on round count alone. One result per numbered round; do not invent missing outcomes.

| ID | Topic | Required deliverable / acceptance criterion | Initial disposition |
|---|---|---|---|
| C1-R3-01 | Baseline reproducibility | Verify artifact hashes and rerun both programs; exact result comparison | BOUNDED: third full run matched both JSON outputs, 6271 checks, zero mismatches; same environment, not independent |
| C1-R3-02 | Specification freeze | Write versioned grammar, types, domains and explicit accept/reject semantics; identify ambiguities | OPEN |
| C1-R3-03 | Canonical parser | Prove or exhaustively test encode/decode inverses within declared domain; malformed, duplicate and trailing cases | OPEN |
| C1-R3-04 | All-policy signatures | Exercise every permitted and forbidden pair for all 15 selectors with fresh synthetic keys; verify signatures separately where relevant | OPEN |
| C1-R3-05 | Cross-context substitution | Test policy, key, algorithm, path, epoch and network substitution under explicit fixture assumptions | OPEN |
| C1-R3-06 | Complete policy tree | Specify shape, ordering, domains and full-tree reconstruction; compare prior C1 formats without assuming compatibility | OPEN |
| C1-R3-07 | Alternate-path enforcement | Falsify membership-only sufficiency; state universal all-path requirement and bypass conditions | OPEN |
| C1-R3-08 | Commitment security games | Define binding, collision and second-preimage games, outer compression and common-mode assumptions | OPEN |
| C1-R3-09 | Quantum oracle model | Define classical signing interfaces, QPT assumptions, query bounds and applicability of reductions | OPEN |
| C1-R3-10 | Hybrid reduction | Develop scoped reduction with surviving-family premise, corruption sets, freshness and concrete loss terms | OPEN |
| C1-R3-11 | Authorization history | Model signing history, cross-path queries, freshness, key rotation and same-message ambiguity | OPEN |
| C1-R3-12 | Typed evidence boundary | Specify verification result types and prevent witness-provided success flags or untrusted state promotion | OPEN |
| C1-R3-13 | Canonical transaction semantics | Reconcile synthetic record with actual transaction and sighash coverage, multi-input/output and amounts | OPEN |
| C1-R3-14 | Authenticated prevout | Specify coherent ledger view and verification of outpoint, amount, policy root and chain context | OPEN |
| C1-R3-15 | Atomic spend and replay | Model concurrent acceptance, state transition atomicity and double-spend/replay counterexamples | OPEN |
| C1-R3-16 | Reorg and rollback | Specify epoch, branch, finality and rollback behavior with explicit liveness assumptions | OPEN |
| C1-R3-17 | Policy loss and compromise | Derive minimal cuts, minimal authorization sets and availability/security tradeoffs; generalize only with proof | OPEN |
| C1-R3-18 | Recovery and migration | Evaluate all migration and recovery paths, downgrade constraints and loss scenarios without live funds | OPEN |
| C1-R3-19 | Formal model | Translate exact semantics into proof-assistant definitions; tool qualification prerequisite | BLOCKED for machine checking |
| C1-R3-20 | Invariant proof checking | Machine-check monotonicity, family necessity, canonicality and all-path obligations with explicit axioms | BLOCKED for machine checking |
| C1-R3-21 | Implementation refinement | Connect parser, compiler, root and verifier to formal specification; independent implementation needed | OPEN |
| C1-R3-22 | Prior-art reconciliation | Pin primary revisions for Miniscript, Simplicity, BIPs and PQ standards; identify reusable semantics and unresolved differences | OPEN |
| C1-R3-23 | Consensus and witness design | Propose precise future validation semantics and resource rules; no claim of activation or deployed support | OPEN |
| C1-R3-24 | Resource envelope | Measure CPU, memory, encoding size and worst-case verifier costs under matched, documented conditions | OPEN |
| C1-R3-25 | Adversarial resource controls | Evaluate malformed inputs and bounded work, parser limits and failure behavior; no live targets | OPEN |
| C1-R3-26 | Regtest baseline | Qualify isolated upstream Bitcoin Core, version and provenance, under separate engineering authorization | BLOCKED pending environment and authorization |
| C1-R3-27 | Candidate regtest | Only after baseline and separately approved candidate implementation: run isolated synthetic positive/negative consensus tests | BLOCKED |
| C1-R3-28 | Interoperability and reproduction | Specify vectors and compare genuinely independent parser/verifier implementations; report divergences | OPEN; independent evidence required |
| C1-R3-29 | Independent scientific review | Request actual critique and reproduction through an authorized public research channel; no inferred endorsement | BLOCKED pending external evidence |
| C1-R3-30 | Final scientific determination | Reconcile all dispositions, proof and counterexamples; decide supported/rejected/indeterminate by scoped claim | OPEN |

The first round records the fresh local replay of Revision 2. It establishes reproducibility of summaries in the tested environment only. The remaining 29 are planned or blocked, not executed. The final gate requires actual evidence, not merely completion of the list.
