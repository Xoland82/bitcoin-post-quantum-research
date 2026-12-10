# C1-PQL R4 — thirty additional research rounds

2026-12-10 | Proposed execution baseline fe0eb65034a754128c2680e8aa9a4ec507617ef9 | PLANNED, not completed.

Additive follow-on to [R3](C1-PQL-R3-ROADMAP.md). IDs C1-R4-01–30 are distinct from R3, C1 and the separately conditional rounds 51–80. First finish/reconcile the R3 sequence. R4 may investigate remaining proof obligations and negative results without treating a documented R3 blocker as closed. If a prerequisite is unavailable, state the blocker and do not claim the dependent validation. No automatic release of any engineering or deployment gate. At each run check the current public HEAD, source versions, preceding reports, actual tool availability and applicable authorization. Reuse artifacts and extend rather than duplicate earlier tests. Exact executable source, commands, versions, expected/observed results, hashes, limitations and disposition for each actually performed test. A source review or manual derivation must be labelled as such. A scheduled attempt is not a completed scientific round. Publish scoped actual reports additively under c1-pql-r4/round-NN/README.md with artifact hashes where available. No fabricated data or claim of improved deployed Bitcoin security.

| ID | Research question | Required evidence/deliverable |
|---|---|---|
| C1-R4-01 | Evidence reconciliation | Reread R3-01–30; claim-level evidence and blockers, no forced admission. |
| C1-R4-02 | Assumption register | Map each proposition to assumptions and counterexample if removed. |
| C1-R4-03 | Specification version delta | Versioned grammar/error-state diff and negative compatibility vectors. |
| C1-R4-04 | Independent parser target | Specify clean-room implementation interface; compare actual independent output only if available. |
| C1-R4-05 | Canonical encoding corpus | Publish bounded positive and negative vector corpus with exact hashes. |
| C1-R4-06 | Cross-language conformance | Compare available implementations against the fixed corpus; report disagreement. |
| C1-R4-07 | Typed verifier errors | Distinguish INVALID, ERROR, UNKNOWN; fail-closed synthetic regression. |
| C1-R4-08 | Algorithm identifier binding | Check algorithm/version substitution with exact signed transcript and provider guards. |
| C1-R4-09 | Key validity boundary | Reconcile encodings, provider key validation and malformed fixtures under pinned standards. |
| C1-R4-10 | Common-mode analysis | Dependency graph for shared hash, provider, RNG and state; no independence assumption. |
| C1-R4-11 | Commitment proof review | Audit R3-08 structural lemma and explicitly attempt falsification. |
| C1-R4-12 | Domain separation conformance | Enumerate typed transcript domains and check disjointness/ambiguity. |
| C1-R4-13 | Quantum reduction audit | Review R3-09/10 game definitions, query bounds and loss terms; mark missing proof. |
| C1-R4-14 | Adversary model sensitivity | Compare fixed/adaptive corruption and signing-history assumptions analytically. |
| C1-R4-15 | Recovery semantics | Check synthetic recovery policies for preservation of all-path authorization. |
| C1-R4-16 | Version/epoch transition | Model upgrade and stale-state rejection; enumerate bounded transition counterexamples. |
| C1-R4-17 | State provenance interface | Specify trust boundary, authenticated references and snapshot coherence. |
| C1-R4-18 | Atomicity regression | Revisit R3-15 with explicit concurrent synthetic interleavings. |
| C1-R4-19 | Rollback consistency | Revisit R3-16 with finite branch-state and reorg histories. |
| C1-R4-20 | Witness accounting | Exact proposed byte/weight accounting only for a specified format; no consensus inference. |
| C1-R4-21 | Resource cost repeatability | Bounded repeated offline timing/memory methodology; report environment and variance. |
| C1-R4-22 | Worst-case rejection cost | Evaluate defensive malformed synthetic inputs under explicit work bounds. |
| C1-R4-23 | Formal proof obligation matrix | Link each lemma to exact model and proof status; machine-check only if qualified tools available. |
| C1-R4-24 | Implementation refinement review | Map executable functions to the specification and counterexamples. |
| C1-R4-25 | Bitcoin proposal delta | Pin primary BIPs and reconcile changes since R3; no inferred activation. |
| C1-R4-26 | Consensus prerequisite audit | Reassess actual isolated regtest readiness and candidate gates; no execution without separate approval. |
| C1-R4-27 | Alternative architecture comparison | Compare reuse of existing policy languages and candidate under matched assumptions. |
| C1-R4-28 | Reproduction package audit | Verify checksums, exact commands, clean replay where possible and limitations. |
| C1-R4-29 | Independent critique reconciliation | Read actual external reviews if present; never invent reviewer or endorsement. |
| C1-R4-30 | Final claim determination | Reconcile all findings, open gates and negative results; retain, revise or reject claims individually. |

Only public Bitcoin research, bounded offline synthetic experiments, no live assets, wallet, network targets, installation, deployment, new consensus implementation or licensing changes without separate applicable authorization. No disclosure of unrelated private information. Retain independent review and formal verification as separate gates. All thirty R4 items are OPEN at roadmap publication. The existing conditional series 51–80 is not admitted.
