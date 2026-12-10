# C1-PQL R6 — integrated scientific research and verification

2026-12-10 | Planning baseline adcbb95758803d22d47cfc4fd60505fe1e94b6e2 | 30 additional work packages | PLANNED, NOT EXECUTED.

Follow-on to [R3](C1-PQL-R3-ROADMAP.md), [R4](C1-PQL-R4-ROADMAP.md) and [R5](C1-PQL-R5-ROADMAP.md). Distinct C1-R6-01–30 identifiers. This series prioritizes research quality, falsification, reproducibility, formal reasoning, qualified computational experiments, and relevance to Bitcoin. It does not open the separate conditional 51–80 extension or promote any previous gate. At planning baseline R3-01 is recorded in its roadmap and R3-02–08 reports exist; R4/R5 have roadmaps, no numbered reports observed. A report, blocked task, planned run and verified result are distinct states.

## Priorities and execution

P0 = execution/evidence integrity and final decision; P1 = material security or engineering question; P2 = bounded exploratory scientific work. Priority is a research work-package classification, not a people score. Preserve the predecessor sequence; reconcile dependencies before each task. Missing upstream evidence blocks dependent conclusions, not independent exploratory methods. No duplicate test counts or promotion of historical results as fresh tests. Use the lowest missing R6 ID after predecessor reports have been reconciled; record negative and blocked dispositions explicitly. Revisit material blockers rather than force a positive outcome. The 30 tasks are finite; stop after R6-30 unless a new scope is authorized.

| ID | Priority | Topic | Required deliverable |
|---|---|---|---|
| C1-R6-01 | P0 | Research execution reliability | Reconcile R3–R5 artifacts and actual executions; identify incomplete experiments, duplicate evidence and blocked resources; publish claim/dependency DAG and a prioritized remediation queue. |
| C1-R6-02 | P0 | Qualified research environment | Inventory available interpreter/compiler/proof tools and crypto providers, exact versions and executable hashes where accessible; execute minimal positive/negative controls. Missing tools remain blockers, no install. |
| C1-R6-03 | P0 | Evidence schema and integrity | Design additive per-experiment manifest with source revision, command, expected/observed data and status; validate missing, altered and ambiguous records on synthetic fixtures. |
| C1-R6-04 | P0 | Reproducible test orchestration | Partition bounded test workloads, record exit status/timeouts and deterministic summaries; test that interrupted runs never become PASS. |
| C1-R6-05 | P0 | Independent-oracle quality | Derive alternate specifications for high-impact existing finite tests; inject synthetic faults to measure detection coverage, not security strength; distinguish author independence. |
| C1-R6-06 | P1 | Formal algebraic model | Prove or exhaustively check minimal selected-edge and cut properties; identify assumptions needed for generalized access structures. |
| C1-R6-07 | P1 | Finite-state specification | Construct typed state-machine semantics for authorization, reference state, errors and transitions; validate reachable finite states and counterexamples. |
| C1-R6-08 | P1 | Proof-to-code refinement | Trace the highest-risk predicate through actual parser, root and verifier code; test divergence against an independently formulated oracle. |
| C1-R6-09 | P1 | Formal proof trust boundary | Check exact theorem statements, axioms, imports and kernel checking if qualified Lean tooling exists; otherwise publish proof obligations, not a verified proof. |
| C1-R6-10 | P1 | Compositional security theorem | State shared-premise failure disjunction, corruption scope and reduction obligations; falsify stronger claims by counterexample; no unsupported quantitative bound. |
| C1-R6-11 | P1 | Quantum fault-tolerance model | Construct transparent symbolic logical/physical resource scenarios from pinned primary research; vary assumptions and separate query counts from hardware resources. |
| C1-R6-12 | P1 | Quantum noise and numerical error | Simulate small synthetic quantum states with declared noise channels; check normalization, probability bounds and exact small-case references. |
| C1-R6-13 | P1 | Cryptographic resource comparison | Compare standardized signature families under matched security assumptions and workloads; calculate measured or declared sizes and uncertainty without equating categories. |
| C1-R6-14 | P1 | Hash compression proof obligations | Revisit R3-08 under alternative explicit assumptions; seek deductive counterexamples and separate idealized model from primitive/protocol guarantees. |
| C1-R6-15 | P1 | Entropy and correlated failure | Model conditional min-entropy and common dependencies with finite synthetic distributions; identify failure of naive additivity; no operational key generation. |
| C1-R6-16 | P1 | Physical energy bounds | Check dimensional consistency of information-processing energy models; sensitivity to temperature and operations; no conversion of theoretical minima into mining or hardware cost. |
| C1-R6-17 | P2 | Astronomical reference frames | Use pinned ephemeris vectors and explicit frame/time conventions; compare numerical transformations with reference values when available. |
| C1-R6-18 | P2 | Orbital model error budget | Compare bounded two-body numerical integrators against analytic or qualified reference trajectories; measure conservation error, convergence and limitations. |
| C1-R6-19 | P1 | Physical versus protocol clocks | Define clock uncertainty and protocol timestamp semantics separately; pin Bitcoin Core source/BIPs; simulate admissible and inadmissible synthetic time sequences. |
| C1-R6-20 | P2 | Signal processing and null controls | Test aliasing, phase drift and multiple comparisons using synthetic periodic signals; preregister statistic and evaluate holdout; no causal claims from correlations. |
| C1-R6-21 | P1 | Dimensionally typed software interfaces | Test exact unit conversion, frame/epoch tagging, overflow and rejection of incompatible physical or protocol inputs; keep non-consensus models isolated. |
| C1-R6-22 | P1 | Numerical and integer differential tests | Compare available languages and arithmetic methods on fixed boundary corpus; report tolerances, rounding and divergences, no false interoperability claim. |
| C1-R6-23 | P1 | Defensive fault injection | Inject bounded synthetic missing, duplicate, inconsistent and stale evidence into lab state transitions; measure fail-closed behavior, no live targets. |
| C1-R6-24 | P1 | Deterministic artifact replay | Run exact archived commands with qualified tools, compare declared outputs and hashes; separate nondeterministic signature bytes from invariant summaries. |
| C1-R6-25 | P1 | Performance and uncertainty | Repeat bounded verifier/model benchmarks, record sample size and dispersion; identify resource limits and instrumentation bias. |
| C1-R6-26 | P1 | Bitcoin integration decision | Reconcile current BIPs and actual pinned Core semantics with candidate assumptions; list incompatible and unimplemented requirements; no new consensus code. |
| C1-R6-27 | P1 | Alternative design trade-offs | Compare candidate, existing policy mechanisms and no-change baseline against common security, availability and resource criteria; no forced candidate retention. |
| C1-R6-28 | P0 | Research artifact and reviewer package | Prepare complete reproducible public research bundle with negative results, provenance, exact scope and independent review questions; no inferred endorsement. |
| C1-R6-29 | P0 | Independent evidence reconciliation | Admit only actual external critiques/reproductions with provenance; record contradictions, missing reviewers and unresolved scientific claims. |
| C1-R6-30 | P0 | Final decision and stop criteria | Integrate R3–R6 by claim; distinguish supported, rejected, conditional, blocked and indeterminate; recommend retain/revise/abandon and explicit remaining gates, not automatic new series. |

## Primary reference starting points

Public search records checked 2026-12-10; revalidate full content, exact versions, errata, scope and applicable primary implementation before relying on them. These are source locators, not completed standard or paper audits.
- NIST FIPS 204 https://csrc.nist.gov/pubs/fips/204/final and FIPS 205 https://csrc.nist.gov/pubs/fips/205/final ; transition/publication index https://csrc.nist.gov/projects/post-quantum-cryptography/publications .
- NASA/JPL Horizons manual https://ssd.jpl.nasa.gov/horizons/manual.html for ephemeris conventions, time, frames and uncertainties.
- Lean proof validation https://lean-lang.org/doc/reference/latest/ValidatingProofs/ ; pin installed version and theorem assumptions when actually executed.
- Bitcoin reference https://developer.bitcoin.org/reference/block_chain.html ; reconcile with exact Bitcoin Core source and applicable BIPs before consensus claims.

## Evidence contract and boundaries

Each report records question, scope, dependency state, falsifiable hypotheses, reference revisions, equations and units, code, actual commands and versions, expected/observed results, artifact hashes where available, uncertainty, limitations, negative findings and disposition. Separate manual deduction, finite model checking, numerical simulation, physical measurement, machine-checked proof, independent reproduction and consensus validation. Use explicit error budgets and independent-oracle design where possible. Publish only scoped Bitcoin-relevant reports and tested artifacts additively under c1-pql-r6/round-NN/README.md. Historical manifests and reports remain unchanged. No invented measurements, independent review or security guarantees. No astrology-as-physics or public time data as secret entropy; retain R5's falsification and non-personal-data boundaries. No private information, live wallets/funds/transactions, external attack targets, installations, rights changes, deployments, new consensus implementation, licensing, or financial/legal actions without separate applicable authorization. No automatic release of any engineering gate. All 30 R6 rounds OPEN at publication.
