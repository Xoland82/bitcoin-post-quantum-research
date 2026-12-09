# Bitcoin post-quantum research program: rounds 21–50

2026-12-09 | 30 sequential research work packages | Baseline: ddb1c42b092eb98d39299ec730ad3620b6d6a87f

This program is an extension of [issue #2](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/2) and the [research index](RESEARCH-INDEX.md). Round 21 contains a completed bounded experiment, not a completed protocol proof. Rounds 22–50 are opened as research tasks; their evidence and outcomes are not yet established. There is no autonomous background execution or guaranteed completion date. Publication is staged and limited to Bitcoin research.

## Dependency and acceptance rules

Each round depends on the admitted evidence from preceding relevant rounds. A failed gate triggers revision or a documented negative result; an unavailable prerequisite is BLOCKED or UNKNOWN, not passed. A later round may explore a clearly labeled conditional branch, but cannot silently promote a failed assumption. All nine multidisciplinary proof areas in issue #2 remain in scope. Every round must provide a precise question, source/version ledger, assumptions and adversary scope, method, reproducible artifact where applicable, falsifier, limitations and decision. Preserve historical integrity snapshots. No real-wallet activity, live funds, attack execution, deployment, license change or engineering authority is granted here. Independent review and isolated node execution require their own evidence/authorization; publication is not scientific validation.

| Round | Research work package | Required deliverable | Falsification / acceptance gate | Status |
|---:|---|---|---|---|
| 21 | Unified protocol candidate and threat model | Candidate C0 scope, fixed-key alternatives, explicit adversary limits; reproducible policy comparison | Reject if policy or threat scope is contradictory; actual proof remains open | BOUNDED CHECK EXECUTED |
| 22 | Cryptographic key and policy commitments | Versioned canonical policy/key schema; binding and opening obligations | Reject ambiguous encodings, uncommitted slots or unsupported policy substitution | OPEN |
| 23 | Transaction and message binding | Exact signed semantic fields and independent parser/serializer fixtures | Reject any accepted mismatch of approved intent and verifier semantics | OPEN |
| 24 | Authorization history and replay | History-level freshness and domain separation model, scoped replay fixtures | Reject unexplained acceptance outside approved intent equivalence | OPEN |
| 25 | Complete spend paths | Enumerate normal, recovery and upgrade paths and their enabling conditions | Reject any unmodeled or unauthorized bypass; assess liveness separately | OPEN |
| 26 | Classical unforgeability | Explicit game, reduction, simulation and quantified loss | Reject circular security premises or a fresh-message gap | OPEN |
| 27 | Quantum unforgeability | QPT adversary, oracle access assumptions and quantum-compatible reduction review | Reject transfer of classical proof without justification | OPEN |
| 28 | Shared cryptographic dependencies | Property-specific dependency ledger and common-assumption failure model | Reject unsupported independence or unaccounted common binding | OPEN |
| 29 | Correlated compromise and outages | Joint compromise/custody/availability scenarios and policy trade-offs | Reject unsupported recovery or security under admitted scenarios | OPEN |
| 30 | Downgrade, stripping and cross-protocol resilience | Key provenance, context and version checks; synthetic negative tests | Reject a path accepted outside its committed context | OPEN |
| 31 | Machine-readable protocol specification | Versioned executable or proof-language semantics and conformance fixtures | Reject unspecified interpretation or non-deterministic semantics | OPEN |
| 32 | Formal authorization invariants | Formal statements for path coverage, history and binding; proof obligations | Reject counterexample or vacuous safety without recovery scope | OPEN |
| 33 | Machine-checkable cryptographic obligations | Proof artifacts and explicit axiom/assumption inventory | Reject unclosed obligations represented as proven | OPEN |
| 34 | State transitions and recovery | Verified transition and rollback model, liveness under stated conditions | Reject unsafe transitions or hidden availability assumptions | OPEN |
| 35 | Counterexamples and independent methods | Differential checking, proof checker/solver comparison, falsifier ledger | Reject unresolved divergence; same-author checks not independent replication | OPEN |
| 36 | BIP and SHRINCS comparison | Version-pinned proposal matrix, matched security goals and assumptions | Reject outdated status or incomparable security target rankings | OPEN |
| 37 | Output, witness and script architecture | Concrete encoding and verification-resource specification | Reject size/stack/validation violations or unspecified consensus changes | OPEN |
| 38 | Consensus, activation and relay | Activation and compatibility model; consensus vs relay analysis | Reject claims of activation or relayability without evidence | OPEN |
| 39 | Wallet, PSBT and hardware signer interoperability | Explicit signing/backup interfaces and conformance test plan | Reject unauthenticated prevout or silently unsupported recovery | OPEN |
| 40 | Isolated regtest validation | Separately authorized engineering scope, test vectors and exact-version node evidence | BLOCK until engineering authorization and isolation; reject failures | OPEN / ENGINEERING GATE |
| 41 | Transaction weight and storage | Exact candidate weight, key/commitment and full witness accounting | Reject incomplete size measurements or unmatched comparisons | OPEN |
| 42 | Verification cost and resource exhaustion | Worst-case validation bounds, controlled benchmark and negative fixtures | Reject unbounded or insufficiently justified resource behavior | OPEN |
| 43 | Energy, hardware and signing cost | Reproducible benchmark method, device versions and uncertainty | Reject unmeasured estimates presented as observations | OPEN |
| 44 | Migration coverage, conservation and recovery | Cohort/lineage accounting, verified policy classification and availability | Reject unknown denominator, double counting or lost legitimate recovery | OPEN |
| 45 | Conditional finality and retirement | Explicit event model, adoption, reorg and retirement gate analysis | Reject unknown risk treated as zero or confirmation as permanent finality | OPEN |
| 46 | Prior-art comparison | Primary literature review and matched candidate baselines | Reject unsupported novelty/superiority; retain negative comparisons | OPEN |
| 47 | Reproducible research dossier | Pinned sources, proof/code/results, manifests and replay instructions | Reject integrity failure or missing essential artifacts | OPEN |
| 48 | Independent mathematical and cryptographic review | External review records and independent reproduction of scoped claims | BLOCK without actual independent reviewers; no inferred endorsement | OPEN / EXTERNAL GATE |
| 49 | Counterexample and risk reconciliation | Disposition of every material finding, unresolved assumption and contradiction | Reject hidden or unresolved critical findings as complete | OPEN |
| 50 | Scientific conclusion and decision | Scoped report: supported, rejected, indeterminate claims; follow-up decision | No security or superiority conclusion beyond verified evidence | OPEN |

## Evidence-first conclusion criteria

Round 50 may conclude supported, rejected or indeterminate for each scoped claim. A concrete protocol security statement requires a reviewed reduction under explicit assumptions, implementation refinement, relevant resource and consensus evidence and independently observed validation. A practical superiority statement additionally requires matched baselines and measured effects. A negative result is an acceptable research outcome. No predetermined success claim or commitment to an unsupported release.
