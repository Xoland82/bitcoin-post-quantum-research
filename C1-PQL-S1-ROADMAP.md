# C1-PQL S1 — thirty-round solution sprint

2026-12-10 | Founder-authorized additional finite research scope | PLANNED / NOT EXECUTED | baseline 63510c97336d3f67866f647ec05c064e0cf64e79.

Goal: deliver the smallest defensible, reproducible solution to explicitly bounded post-quantum Bitcoin authorization problems, or a falsified/indeterminate determination when the evidence does not support a candidate. This is not a promise of a cryptographic breakthrough, a new primitive, deployment, or a universal security proof.

## Relationship to prior work

Priority solution lane C1-S1-01–30, ahead of the remaining scheduled R3–R8 work, using the existing C1-PQL research execution capacity. Preserve all prior evidence and roadmaps. Reuse relevant artifacts from R2, R3-02–10, QTR and QRI-01–09; route results back to corresponding R3/R7/R8 obligations and do not repeat already executed experiments or count a single result as two new experiments. After S1-30 has a scoped determination, resume remaining R3–R8 in order, within the authorized finite attempts. This scheduling priority does not waive scientific prerequisites or authorize the separately conditional 51–80 extension.

Primary existing references: [R2](c1-pql-validation-r2/README.md), [R3-10](c1-pql-r3/round-10/README.md), [R3 roadmap](C1-PQL-R3-ROADMAP.md), [R7 publication contract](C1-PQL-R7-ROADMAP.md), [R8 evidence closure](C1-PQL-R8-ROADMAP.md), [QTR](research-paper/QUANTUM-THREAT-SOURCE-REVIEW-20261210.md), [QRI](research-paper/QRI-RESEARCH-REQUESTS-20261210.md). Read exact current versions and prior round artifacts before work. At planning baseline R3-11 is not documented; S1 begins there with a bounded authorization-history solution, not a new unrelated architecture.

## Work packages

| ID | Topic | Required solution deliverable / falsification gate |
|---|---|---|
| C1-S1-01 | Authorization history | Implement a small synthetic reference state machine separating signature validity, grant and consumption. Exercise already-authorized transcript, missing grant, replay and legitimate retry. Compare distinct finite oracle; retain counterexamples. R3-11 prerequisite. |
| C1-S1-02 | State identity | Bind authorization to immutable synthetic context and version; test old state, ambiguous identity and changed scope. Explicitly state which evidence is trusted. |
| C1-S1-03 | Atomic transition | Specify and test finite competing-consumption histories; distinguish safety and liveness. No assumption of actual Bitcoin consensus. |
| C1-S1-04 | Recovery and rotation | Evaluate synthetic crash, backup rollback, key rotation and lost state; require preservation of current authorization constraints or explicit refusal. |
| C1-S1-05 | Typed verifier boundary | Define VALID/INVALID/ERROR/UNKNOWN contract, reject witness-supplied verdicts; run negative controls. |
| C1-S1-06 | Canonical context | Construct versioned abstract transcript and independent encoding oracle; reject ambiguity and cross-context substitutions. No production wire format. |
| C1-S1-07 | All-path policy | Compare candidate finite policy with original truth tables and R3-07 counterexamples; no alternate-path bypass within declared domain. |
| C1-S1-08 | Integrated state-policy model | Compose S1-01–07 only where supported; execute cross-component and failure cases, otherwise document unresolved dependencies. |
| C1-S1-09 | State-machine proof | State initial state, transitions, invariant and induction obligations; prove/refute single consumption and authorization safety in the specified abstract model. |
| C1-S1-10 | Freshness reduction | Revisit R3-10 conditional extraction using legitimate history; distinguish replay from forgery and identify missing assumptions. No attack procedure. |
| C1-S1-11 | Commitment boundary | Reconcile full-policy commitment and domain assumptions; scoped proof or counterexample; no additive security-bit claim. |
| C1-S1-12 | Crypto agility | Define versioned transition rule preserving required policy across synthetic algorithm changes; reject unauthorized fallback. |
| C1-S1-13 | Dependency sensitivity | Model common hash/provider/state dependencies; identify which surviving-family guarantee actually holds under explicit abstract failure assumptions. |
| C1-S1-14 | Formal proof qualification | Inventory already available proof tools and minimal controls; map supported lemmas to exact statements. If unavailable, retain manual proof/blocked status, no installation. |
| C1-S1-15 | Minimal viable candidate | Select smallest supported defensive model or no-change baseline; publish exact specification, assumptions, rejected alternatives and unresolved obligations. |
| C1-S1-16 | P2MR comparison | Pin BIP-360 and relevant BIPs; compare policy and exposure assumptions; distinguish proposal from activation. |
| C1-S1-17 | SHRINCS comparison | Review exact accessible specification and proof status; compare state, recovery and policy assumptions, with missing sources explicit. No claim of superiority. |
| C1-S1-18 | PQ signature comparison | Match ML-DSA/SLH-DSA and other applicable candidates by security targets and functionality; separate declared and measured sizes and costs. |
| C1-S1-19 | Migration policy | Test synthetic old/new policy histories for preservation of authorized semantics, rollback and downgrade refusal; no live migration. |
| C1-S1-20 | Recovery tradeoffs | Derive minimal loss/availability conditions for selected abstract policy; reject recovery that silently weakens security. |
| C1-S1-21 | Quantum assumption review | Review pinned QTR/QRI original sources, available errata, symbolic defensive assumptions and uncertainty; no practical key recovery or operational attack modeling. |
| C1-S1-22 | Resource constraints | Measure bounded candidate verification/serialization using available qualified tools and synthetic data; document limits and variance, or exact blocker. |
| C1-S1-23 | Negative-case adequacy | Execute deliberately faulty abstract controls, malformed synthetic evidence and boundary cases; report whether oracle detects each known fault. |
| C1-S1-24 | Differential replay | Run a separately formulated reference oracle or implementation over same public synthetic vectors; common authorship explicitly marked. |
| C1-S1-25 | Integrated regression | Compare selected version to original baseline and counterexample corpus; preserve failures, expected/observed data and minimal corrective diff. |
| C1-S1-26 | Reproduction package | Publish exact code, commands, environment, hashes, expected results and clean replay output; independent replication not inferred. |
| C1-S1-27 | Bitcoin compatibility gap | Pin actual relevant BIPs and accessible Core source; document future witness/consensus, resource and deployment gaps without implementing new consensus. |
| C1-S1-28 | External critique readiness | Prepare narrowly scoped review questions and reproduction instructions; assess actual public scientific critique if present; no automatic outreach or endorsement. |
| C1-S1-29 | Evidence-to-claim audit | Audit every candidate claim against proofs, tests, scope, counterexamples and exact public revisions; downgrade unsupported claims. |
| C1-S1-30 | Solution determination | Publish consolidated candidate, retain/revise/reject/indeterminate decisions, reproducibility map, proof obligations and independent/consensus gates. Stop S1; resume existing authorized series only. |

## Publication, execution and stop contract

R7 solution publication contract applies. In each execution read current public HEAD and prior checkpoints; execute one bounded actual task, prefer tiny positive/negative controls if tooling is uncertain. Save materially new verified safe public Bitcoin-only source findings, positive and negative results, code, tests, derivations and solutions as versioned artifacts under c1-pql-s1/round-NN/. Store final scoped report at README.md only when the task has a substantiated disposition; incomplete attempts with actual new evidence are additive checkpoints, never PASS or counted as completed experiments. A blocked prerequisite remains blocked for dependent claims; if a task has a justified negative/indeterminate determination, independent tasks may proceed without assuming it passed. No repeated empty reports. Record command/tool versions, actual output, hashes, source revisions, assumptions and limits where available. No unsupported novelty, proof or effectiveness claims. Update research index/source register for material findings without modifying historical manifests. For each write verify exact public repo ID, expected HEAD, additive diff, non-forced fast-forward and readback. Conflict means revalidate, never overwrite. Report actual commit or storage failure.

Bounded offline defensive synthetic work only. No private information or repositories, real wallets/keys/funds, live transactions, external targets, practical cryptanalytic attack construction, installation, rights changes, deployment, new consensus implementation, licensing changes or financial/legal actions. No independent reproduction, security improvement or production readiness inferred from finite experiments. No automatic new series after S1 and already approved R3–R8. Scheduling attempts are not research results; no guaranteed completion date.

## S1-03 determination — 2026-12-10

[Bounded atomic consumption and revocation](c1-pql-s1/round-03/README.md): actual finite experiment and scoped induction; no implementation or Bitcoin consensus proof. Continue S1-04 without repeating this round.

## S1-04 determination — 2026-12-10

[Bounded recovery, rollback and rotation](c1-pql-s1/round-04/README.md): conditional induction and information limitation plus finite validation. Actual durable authority, distributed and consensus proofs remain open. Next S1-05.

## S1-05 determination — 2026-12-12

[Typed verifier boundary and witness non-authority](c1-pql-s1/round-05/README.md): bounded finite validation; authentication, binding and current-authority premises remain open. Next S1-06; no duplicate round.
