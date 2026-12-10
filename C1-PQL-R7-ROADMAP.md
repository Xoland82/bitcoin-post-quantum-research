# C1-PQL R7 — scientific solutions and engineering validation

2026-12-10 | Planning baseline 535b14e49466c1ffa2771a553311aecc92e604fa | 30 additional work packages | PROVISIONAL FINAL SERIES / PLANNED / NOT EXECUTED.

Follow-on to [R3](C1-PQL-R3-ROADMAP.md), [R4](C1-PQL-R4-ROADMAP.md), [R5](C1-PQL-R5-ROADMAP.md) and [R6](C1-PQL-R6-ROADMAP.md). Distinct IDs C1-R7-01–30. Preserve and reconcile earlier work; no automatic admission to the separate conditional 51–80 extension. At planning baseline R3-01 is recorded in its roadmap and R3-02–08 reports exist; R4–R6 roadmaps exist, with no numbered reports observed. Do not equate reports with passed validation. A large backlog is not a scientific achievement.

## Solution publication contract — applies across the research series

Publish materially relevant actual findings, including useful negative results and supported candidate solutions, with the exact problem, source/baseline revision, assumptions, derivation, implementation or pseudocode, acceptance conditions, test code, commands, runtime/tool versions, actual expected/observed results, artifact hashes where available, counterexamples, limitations and remaining dependencies. Use clearly separated states: PROPOSED, PARTIAL, BOUNDED LAB VALIDATED, INDEPENDENTLY REPRODUCED (only with actual external evidence), REJECTED, BLOCKED or INDETERMINATE. Formal proof status and runtime/consensus validation remain separate dimensions. A proposed solution is not a demonstrated one; a synthetic reference implementation is not deployed Bitcoin code. No universal security, novelty, superiority or production-readiness claim follows from a finite test.

Store R7 reports additively under c1-pql-r7/round-NN/README.md; store candidate lab source and results in that round's versioned subdirectory. Link a candidate to its exact report and prior counterexample. Keep baseline files, historical manifests and failed results intact; changes are separate, reviewable research candidates. Earlier rounds may publish equivalent solution artifacts within their own directories. If no solution is demonstrated, publish an accurate negative/partial/blocked result rather than manufacturing a success. No unrelated private information or unreviewed content; public Bitcoin relevance is required. Quality and falsifiability outrank schedule and count.

## Work packages

P0 = material evidence/execution reliability or decision gate; P1 = high-impact scientific/engineering solution; P2 = bounded exploratory cross-domain study.

| ID | Priority | Topic | Required deliverable |
|---|---|---|---|
| C1-R7-01 | P0 | Claim-to-solution triage | Reconcile R3–R6 determinations and blockers; identify the minimal high-impact solvable problems, acceptance criteria and reasons to abandon infeasible claims. |
| C1-R7-02 | P0 | Research execution recovery | Review actual failed/partial runs; qualify available tools with control experiments; build a bounded checkpoint/retry protocol that never converts interruption into PASS. |
| C1-R7-03 | P0 | Solution admission contract | Specify versioned candidate, problem, assumptions, acceptance oracle, evidence and reproduction status; exercise positive, negative and incomplete synthetic records. |
| C1-R7-04 | P0 | Minimal counterexample corpus | Extract reproducible smallest counterexamples from prior rounds; preserve original failures and expected outcomes as a permanent regression corpus. |
| C1-R7-05 | P1 | Canonical encoder/parser remediation | If the earlier duplicate-key domain mismatch remains, propose a minimal aligned guard in a separate lab candidate; compare original and revised behavior with positive and negative vectors. |
| C1-R7-06 | P1 | Typed policy evaluator | Propose explicit selector and verification-mask domains, excluding coercions and unknown bits; verify exhaustively over declared finite domains and boundary controls. |
| C1-R7-07 | P1 | Verification result algebra | Prototype a typed VALID/INVALID/ERROR/UNKNOWN interface in a synthetic lab; test fail-closed composition and provider-error propagation. |
| C1-R7-08 | P1 | Canonical signed transcript | Design a versioned, unambiguous synthetic transcript with explicit algorithm/key/path/context domains; demonstrate encoding and negative substitution controls. |
| C1-R7-09 | P1 | All-path enforcement solution | Construct a restricted policy compiler and finite reference interpreter that require every admitted alternative path to satisfy the declared policy; compare to the R3-07 counterexamples. |
| C1-R7-10 | P1 | Complete tree construction | Develop an additive candidate reference function for canonical whole-tree reconstruction, with independent structural oracle and duplicate/shape negative controls. |
| C1-R7-11 | P1 | Commitment proof refinement | Try to strengthen or refute the R3-08 structural lemma using explicit domains, game definitions and collision-event accounting; publish only justified deductions. |
| C1-R7-12 | P1 | Hybrid security proof candidate | Specify surviving-family, corruption and signing-history premises; derive a scoped reduction or identify missing lemmas; do not claim a concrete security bound without proof. |
| C1-R7-13 | P1 | Algorithm agility without downgrade | Develop a finite version/algorithm-transition specification; test policy-preserving transitions and reject unauthorized legacy fallbacks. |
| C1-R7-14 | P1 | Recovery under key loss | Construct candidate synthetic recovery policies and minimal-cut analyses; check both availability and all-path authorization without weakening either silently. |
| C1-R7-15 | P1 | State authentication contract | Specify an explicit reference-state evidence interface and fail-closed handling of unavailable or inconsistent synthetic prevouts; no claim of actual ledger authentication. |
| C1-R7-16 | P1 | Atomic authorization and spend model | Prototype a finite state-transition reference model with replay, concurrency and competing synthetic operations; verify safety and clarify liveness assumptions. |
| C1-R7-17 | P1 | Rollback-aware policy model | Derive rollback and version/epoch consistency requirements; run bounded branch-history tests; avoid claims of absolute finality. |
| C1-R7-18 | P1 | Resource-safe verification interface | Specify finite limits and rejection-before-expensive-work requirements for synthetic parsers/verifiers; test boundary conditions and measure only available instrumentation. |
| C1-R7-19 | P1 | Alternative design elimination | Compare minimal candidate designs against a no-change baseline and existing policy mechanisms with matched assumptions; reject unnecessary complexity. |
| C1-R7-20 | P1 | Quantum and physical feasibility envelope | Use pinned primary research and parameter sensitivity to assess candidate claims; distinguish logical query models, physical resource scenarios and actual measurement. |
| C1-R7-21 | P2 | Time and astronomy-derived model constraints | Reuse qualified R5/R6 astronomical and clock-error findings to improve non-consensus time test fixtures; prohibit predictable public signals as secret entropy. |
| C1-R7-22 | P1 | Exact arithmetic and numerical robustness | Produce reproducible boundary vectors for integer serialization, units and rounding in isolated models; compare available language implementations. |
| C1-R7-23 | P1 | Formal theorem-to-code correspondence | Map candidate code to exact theorem statements, proof assumptions and executable tests; machine-check only in an already qualified environment. |
| C1-R7-24 | P1 | Differential reference implementation | Develop a second separately formulated synthetic implementation or test oracle; report actual equivalence scope and common authorship; do not claim independence. |
| C1-R7-25 | P0 | Integrated candidate regression | Run available bounded acceptance, rejection and error tests against the selected candidate, pinned original baseline and counterexample corpus; publish failures and exact changes. |
| C1-R7-26 | P0 | Reproducible candidate package | Package minimal source, vectors, commands, dependency inventory, checksums and limitations; replay in available isolated tools and distinguish self-reproduction from external replication. |
| C1-R7-27 | P1 | Bitcoin applicability and integration gap | Reconcile actual pinned Bitcoin Core/BIPs with candidate preconditions; document what remains unimplemented or incompatible and why; no new consensus implementation. |
| C1-R7-28 | P0 | Research solution publication audit | Verify that every admitted positive, negative or withdrawn candidate has public evidence, exact revision and claim status; remove no historical evidence and correct unsupported claims additively. |
| C1-R7-29 | P0 | Independent critique and resolution | Review actual external reproduction and criticism if available; publish reasoned responses, unresolved contradictions and missing evidence; no invented endorsement. |
| C1-R7-30 | P0 | Provisional final scientific determination | Publish solution catalog and claim-specific decisions retain/revise/reject/indeterminate; specify remaining blockers and stop the finite program without automatically opening another series. |

## Execution limits and stop criteria

Before each run verify public repository identity, current HEAD, preceding evidence and source revisions; reconcile R3 through R6 in order and inspect unresolved prerequisites. Never treat a missing prerequisite as satisfied; record the exact blocker. Reuse earlier artifacts rather than repeat tests for counts. Bounded offline synthetic defensive research only; no real wallets, funds, keys, live transactions, external targets, installation, rights changes, deployment, new consensus implementation, licensing changes or financial/legal actions without separate applicable authorization. Preserve R5 non-personal-data and empirical falsification boundaries; no astrology-as-physics or predictable public signal as secret entropy. Review current primary sources where material. For public writes use a checked additive diff, expected current HEAD and non-forced fast-forward, then read back; reconcile conflicts without overwriting. All 30 R7 packages OPEN. R7-30 is a finite stopping point, not authorization for another series. Schedule capacity is not proof of completed research. 
