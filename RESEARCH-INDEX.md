# Bitcoin post-quantum research — current index and multidisciplinary review agenda

2026-12-09 | Round 20 | Research status: exploratory, bounded models checked internally; concrete protocol and independent validation outstanding.

The original README and SHA256SUMS remain the historical rounds 01–12 snapshot. This additive index provides current navigation without modifying those bytes. The earlier public issue #1 remains an open invitation, not evidence of expert review.

## Research map

| Rounds | Scope |
|---|---|
| [01–12](README.md) | Access structures, safe migration, dependencies, semantic binding, recovery, common representations |
| [13](round13/README.md) | Authorization-history closure |
| [14](round14/README.md) | Canonical authorization records |
| [15](round15/README.md) | Policy semantics and reference state |
| [16](round16/README.md) | Consensus view revalidation |
| [17](round17/README.md) | Migration persistence |
| [18](round18/README.md) | Coverage and conditional finality |
| [19](round19/README.md) | Local conservation and allocation bounds |
| [20](round20/README.md) | Global graph flow bounds |

## Research application: multidisciplinary proof gates

All gates below are proposed research requirements, not completed milestones or external reviewer endorsements. Prior art and counterexamples must be considered. No novel cryptographic primitive or demonstrated Bitcoin security gain is claimed.

| Discipline | Required evidence before a concrete security claim |
|---|---|
| Cryptography | Explicit classical/quantum adversary and oracle model, committed keys and algorithms, message freshness across authorization histories, reduction for a surviving check, common binding assumptions, recovery and downgrade analysis |
| Mathematics and optimization | General theorem scope, proof or counterexample, globally feasible accounting, independent review of derivations |
| Quantum computing | Property-specific attack/resource assumptions from primary research, sensitivity and uncertainty; no unsupported break-date forecast |
| Bitcoin Core and protocol engineering | Exact future output and script semantics, activation/adoption scope, consensus versus relay, witness weight and verifier resource limits, interoperability and separately authorized isolated test environment |
| Formal verification | Machine-readable specification, explicit invariants, refinement to the implementation, proof checker and reproducible proof artifacts; finite tests are not general proofs |
| Digital forensics and provenance | Exact source revisions, artifact hashes, coherent reference views, verified frontier/fee accounting, unknowns and contradictions preserved |
| Security engineering | Complete enabled/recovery paths, common-mode dependencies, signer state/rollback, key custody and negative tests; safety distinct from availability |
| Distributed systems | Common-prefix and liveness assumptions, reorganization, conditional finality, migration persistence and measured effects |
| Scientific methodology | Matched baselines, explicit metrics and falsification criteria, reproducible experiments, limitations, independent critique and prior-art review |

## Next research gate: unified candidate specification

Prioritize one explicit restrictive future Bitcoin output cohort and one candidate authorization policy, compared with relevant existing proposals and standardized algorithms at matched security targets. Specify intended semantic equivalence, all paths and recovery, canonical encodings, commitments, verifier and signing interfaces, adversary scope, and migration state. Establish a scoped security reduction and a full resource comparison before proposing deployment or claiming superiority. Keep source facts, assumptions, proofs, test results and observed real effects separate. Existing Bitcoin semantics are not treated as defects merely because a synthetic counterexample fails.

Independent reviewers are invited to challenge the assumptions and reproduce the programs. Public availability is not a license grant, peer review or endorsement. No live funds, attack execution or deployment are authorized by this research agenda.

## Research program 21–50

- [Round 21: unified candidate and threat model](round21/README.md) — bounded policy experiment executed; concrete protocol proof open.
- [Sequential research roadmap 21–50](ROADMAP-21-50.md) — remaining research tasks and evidence gates, not completed results.

## Round 22 and conditional extension

- [Round 22: key and policy commitment precursor](round22/README.md) — bounded record and digest fixtures executed; cryptographic proof and consensus opening verifier remain open.
- [Conditional extension 51–80](ROADMAP-51-80.md) — thirty additional planned research tasks, subject to the round 50 conclusion. Rounds 23–50 remain the execution priority.

## Consolidated validation 23–50

- [Validation dossier, all 28 open roadmap dispositions](validation-23-50/README.md): actual offline PQ signatures, conditional reduction, bounded SAT checks, prior replay, prior-art comparison and direct-mapping rejection. Round 50 result indeterminate for Bitcoin security; extension 51–80 remains gated.

## C1 remediation

- [Complete tree binding precursor](c1-remediation/README.md): version reconciliation and bounded tree check; no new consensus rules or validated security claim.

## C1 validation chain

- [C1-02–03 laboratory opening and hybrid verifier](c1-validation-02-03/README.md) — executed bounded checks.
- [C1-02–13 validation chain](C1-VALIDATION-ROADMAP.md) — open remediation gates; no admission to 51–80.

- [C1-04–05 anchored reference and commitment obligations](c1-validation-04-05/README.md) — bounded reference/signature checks and conditional binding argument; no actual consensus or cryptographic proof closure.

- [C1-L01 mathematical authorization DSL and follow-on gates](c1-policy-language/README.md) — bounded compiler/evaluator checks; no new consensus rules or established novelty.

- [C1-L02–L07 consolidated language validation](c1-language-validation/README.md) — executed cross-language evaluator and real policy-bound lab signatures; full consensus and independent validation open.

- [C1-PQL Revision 2](c1-pql-validation-r2/README.md) — bounded integrated synthetic policy/transaction/signature checks; fresh replay matched.
- [C1-PQL R3: 30 additional research rounds](C1-PQL-R3-ROADMAP.md) — one bounded baseline replay; 29 planned or blocked; no admission to 51–80.

## Research program update — 2026-12-10

This dated update supersedes earlier planning-only counts above without rewriting historical records. R3-01 is recorded in the roadmap; R3-02–10 reports exist. A recorded report does not imply successful validation. See [R3-09](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/a75095c2fe9eb6b34cee1b1a02d153832011207a/c1-pql-r3/round-09/README.md) (conditional oracle game) and [R3-10](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/a75095c2fe9eb6b34cee1b1a02d153832011207a/c1-pql-r3/round-10) (conditional reduction and bounded finite model checks with published source/results). All subsequent validation gates remain open.

| Series | Scope at this snapshot |
|---|---|
| [R3](C1-PQL-R3-ROADMAP.md) | 30 work packages; 10 recorded, mixed dispositions |
| [R4](C1-PQL-R4-ROADMAP.md) | 30 planned technical/formal investigations |
| [R5](C1-PQL-R5-ROADMAP.md) | 30 planned interdisciplinary investigations |
| [R6](C1-PQL-R6-ROADMAP.md) | 30 planned integrated scientific verification packages |
| [R7](C1-PQL-R7-ROADMAP.md) | 30 planned solution-development and validation packages |
| [R8](C1-PQL-R8-ROADMAP.md) | 30 planned evidence closure and solution verification packages |

See the [scientific research principles](RESEARCH-PRINCIPLES.md). No independent reproduction, new consensus implementation or deployed Bitcoin security improvement is implied by these planning and laboratory records. Conditional extension 51–80 is not admitted.

## New external research signal — 2026-12-10

- [QTR-20261210-01: distributed quantum threat and defensive authorization resilience](research-paper/QUANTUM-THREAT-SOURCE-REVIEW-20261210.md) — proposed source review routed into existing R3–R8 work; not an executed round or Bitcoin security result.

## QRI research intake — 2026-12-10

- [QRI-01–09: defensive cryptography, state, migration and resource research requests](research-paper/QRI-RESEARCH-REQUESTS-20261210.md) — scoped extensions of existing research questions, not completed rounds.

## S1 priority solution sprint — 2026-12-10

- [C1-PQL S1: 30 defensive solution research packages](C1-PQL-S1-ROADMAP.md) — proposed finite priority lane, existing R3–R8 retained; no completed S1 experiments or new security claim at admission.

## R3-10 supplementary recheck — 2026-12-10

- [Executable arithmetic/set recheck](c1-pql-r3/round-10/recheck-20261210/README.md): all archived finite-model result fields matched; 15,360 path and 3,840 context comparisons, zero mismatches. Common authorship, not independent replication or new numbered round.
- [Join the research](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/6): open international participation and review invitation.

## R9 integrated solution research — 2026-12-10

- [30 additional research and solution packages](C1-PQL-R9-ROADMAP.md) — planned after S1 and R3–R8, distinct scope; no completed R9 experiments at admission.
- [Binding research and publication rule (EN/DE)](RESEARCH-PUBLICATION-RULE.md) — evidence, publication, worldwide critique and separate license/release approval.

## Shared licensing and legal/forensic review — 2026-12-10

- [BRP-02 shared licensing, legal and forensic assurance](research-paper/BRP-02-SHARED-LICENSING-LEGAL-FORENSIC-REVIEW-20261210.md) — source-backed proposal, not a rights grant or compliance certification; [machine-readable preflight](research-paper/BRP-02-SHARED-LICENSING-PREFLIGHT-20261210.json).

- [BRP-02 decision and evidence packet](research-paper/BRP-02-DECISION-AND-EVIDENCE-PACKET-20261210.md) — revalidated key legal sources, exact decision fields and preparation-state controls; no license grant.

## S1-01 — first bounded solution result

- [Authorization-history reference model](c1-pql-s1/round-01/README.md): 11,110 prefix-transition comparisons across 10,000 length-four histories; zero observed violations and four deliberate defects detected. Synthetic model only; context, concurrency, persistence and cryptographic obligations remain open.

## S1-01 scoped license grant — 2026-12-10

- [License notice and exact scope](c1-pql-s1/round-01/LICENSE-SCOPE.md): MIT for the original experiment.js version, CC BY 4.0 for the original report and result data, only rights actually held by the grantor. All recipients equally included. No repository-wide license, formal release or scientific certification.

## BRP-03 — international visibility and legal assurance

- [Approved integrated workstream](research-paper/BRP-03-GLOBAL-SCIENTIFIC-VISIBILITY-20261210.md) and [exact public-tree scope baseline](research-paper/BRP-03-PUBLIC-SCOPE-BASELINE-20261210.json). Three version-bound grants only; indexing, independent rights review and actual audience effects remain separate.

## S1-02 — state identity and scope binding

- [Bounded state identity experiment](c1-pql-s1/round-02/README.md): 29184 finite comparisons, 0 mismatches, fourteen malformed/ambiguous controls denied, eight deliberate defects detected. Trusted state and verifier premises assumed; no integrated cryptographic proof.
- [Consolidated continuation and open gates](research-paper/CONTINUATION-AND-OPEN-GATES-20261210.md).

## BRP-03 reproducibility follow-up

- [Publication and replay review](research-paper/BRP-03-REPRODUCIBILITY-AND-PUBLICATION-REVIEW-20261210.md) — fixed S1-01/02 executable regression checks added to existing CI; actual run evidence separate. Atom feed updated without rewriting historical entries.

## G1 — geometry and geology interdisciplinary research

- [30 planned additional packages](C1-PQL-G1-ROADMAP.md); [executed preliminary domain-cut comparison](c1-pql-g1/precursor-20261210/README.md), 38 comparisons, zero mismatches; not a numbered round.

- [G1 dependence bounds and ranking counterexample](c1-pql-g1/dependence-bounds-20261210/README.md): manual sharp bounds and finite enumeration; checkpoint for G1-09/20/25, no new round or Bitcoin probability.

- [G1 exact dependence laboratory and sharp joint difference](c1-pql-g1/dependence-lab-20261210/README.md): 4/6/8-outcome histogram enumeration, exact integer bounds and negative controls; supplementary checkpoint only.

- [Pinned S1/G1 replay regression](tools/check-s1-replay.cjs): extends existing replay to the two dependence checkpoints with exact output and source blob checks; CI outcome verified separately, not external replication.

- [G1 higher-order dependence and exact LP certificates](c1-pql-g1/higher-order-lab-20261210/README.md): six sharp extrema under pairwise independence and parity counterexamples; supplemental checkpoint only.

- [G1 sharp heterogeneous marginal bounds](c1-pql-g1/heterogeneous-marginal-lab-20261210/README.md): six analytical endpoints and all heterogeneous tuples on three finite grids, no numbered round.

## Scientific works metadata

- [ORCID works catalog](research-paper/ORCID-WORKS-CATALOG-20261210.md) and [BibTeX candidates](research-paper/ORCID-WORKS-CANDIDATES-20261210.bib): 34 pinned public report candidates for review and deduplication; no account import or DOI claimed.

## S1-03 — atomic transition

- [Bounded atomic consumption and revocation model](c1-pql-s1/round-03/README.md): 93312 finite histories, 373258 checks, zero violations, five deliberate defects detected. No distributed or protocol guarantee.

## S1-04 — recovery and rotation

- [Bounded recovery, rollback and rotation assurance](c1-pql-s1/round-04/README.md): 132858 prefixes, 797156 checks, zero violations, four weakened variants detected; indistinguishability witness. Trusted atomic durable authority is a premise.

## Dated development and ORCID reconciliation — 2026-12-10

- [Research development and ORCID status](research-paper/RESEARCH-DEVELOPMENT-AND-ORCID-STATUS-20261210.md): exact remote baseline and CI observations, S1-04 status, 38-record export reconciliation, duplicate candidates, five proposed Featured Works and next documentation gates. No profile write, new result or formal release.

## G1 supplementary migration observation checkpoint — 2026-12-11

- [Domain-aware observation bounds](c1-pql-g1/migration-observation-20261211/README.md): 15,552 feasible-set comparisons and 432 duplication-invariance comparisons, zero mismatches; shared-domain counterexample. Bounded synthetic evidence inference, not a numbered round or real migration assessment.

## G1 quantum-search observation checkpoint — 2026-12-11

- [Quantum search is not an absence certificate](c1-pql-g1/quantum-search-observation-20261211/README.md): 1,280 exact rational probability comparisons, 256 possible-world sets, zero oracle differences; classical simulation only, not a numbered round.

## G1 ideal query-budget checkpoint — 2026-12-11

- [Minimax ideal-query budgets](c1-pql-g1/quantum-query-budget-20261211/README.md): 588 schedule-budget pairs, exact rational results and matched classical query comparator; no hardware advantage or numbered round.

## Q1 and ORCID publication update — 2026-12-12

- [Q1 roadmap](C1-PQL-Q1-ROADMAP.md), [partial source review](c1-pql-q1/source-review-20261212/README.md): 30 planned packages; no numbered completion or practical attack claim.
- [Development status](research-paper/RESEARCH-DEVELOPMENT-AND-ORCID-STATUS-20261212.md), [ORCID reconciliation](research-paper/ORCID-DUPLICATE-RECONCILIATION-20261212.md), [canonical candidate bibliography](research-paper/ORCID-WORKS-CANONICAL-20261212.bib): current remote snapshot, duplicate evidence, 39 unique reference keys/URLs, standing publication authority; no ORCID profile mutation.

## S1-05 — typed verifier boundary — 2026-12-12

- [Bounded verifier and witness non-authority model](c1-pql-s1/round-05/README.md): 17,280 synthetic comparisons, zero oracle differences, five deliberate defective variants detected; no actual cryptographic verification or Bitcoin security result.
- [S1-05 ORCID candidate](research-paper/ORCID-S1-05-ADMISSION-20261212.md) — pinned report, one new metadata candidate, account update not performed.

- 2026-12-14: [C1-S1-06 canonical abstract transcript](c1-pql-s1/round-06/README.md): 16 finite round trips, 112 malformed-case rejections and 16 distinct context substitutions; **BOUNDED FINITE LAB VALIDATION**, not cryptographic or Bitcoin consensus security.

## Q1 / S1 external source update — 2026-12-15

- [15 December source review](c1-pql-q1/source-review-20261215/README.md): Hashcover, SHRINCS recovery, PSBT approval-state recovery, quality assurance and migration resource evidence. Partial literature checkpoint, no new completed round or original experiment.
