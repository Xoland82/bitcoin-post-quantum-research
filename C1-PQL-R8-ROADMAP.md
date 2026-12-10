# C1-PQL R8 — evidence closure and solution verification

2026-12-10 | Planning baseline f4601d702eecf257e911cbfeb9cd910ef7dbb8ec | 30 additional work packages | PLANNED / NOT EXECUTED.

Explicitly authorized follow-on to [R3](C1-PQL-R3-ROADMAP.md), [R4](C1-PQL-R4-ROADMAP.md), [R5](C1-PQL-R5-ROADMAP.md), [R6](C1-PQL-R6-ROADMAP.md) and [R7](C1-PQL-R7-ROADMAP.md). Distinct C1-R8-01–30 identifiers. R7's provisional stop is superseded only for this additional finite research scope; its solution publication contract and all technical, engineering and safety gates remain in force. No admission to the separate conditional 51–80 extension. Planning observation: R3-01 recorded in its roadmap and R3-02–08 reports exist; R4–R7 roadmaps exist with no numbered reports observed. Documentation is not successful validation.

## Method and priority

Close evidence gaps before claiming solutions. Reconcile predecessor reports in order; a blocked disposition is not evidence that a prerequisite passed. P0 = execution/evidence integrity or material decision; P1 = high-impact proof or engineering verification; P2 = bounded exploratory physical/astronomical research. Each work package must add a distinct question or evidence beyond prior rounds; where no added value exists, document the reason and reuse existing evidence without counting it as a new experiment. Prefer controlled, reproducible computations over repetitive summaries. Report actual failures and retryable blockers; do not fabricate completion to satisfy scheduling targets. 

| ID | Priority | Topic | Required deliverable |
|---|---|---|---|
| C1-R8-01 | P0 | Claim closure inventory | Build a machine-readable ledger of R3–R7 claims and unresolved prerequisites; reconcile evidence by exact revision, distinguish failed attempts from completed rounds. |
| C1-R8-02 | P0 | Execution bottleneck closure | Reproduce material execution blockers with small controls; test checkpoint/resume and explicit timeout states; provide actual executable recovery evidence or retain BLOCKED. |
| C1-R8-03 | P0 | Evidence dependency consistency | Validate a dependency graph against missing, circular, superseded and contradictory evidence using synthetic fixtures; prevent unsupported claim promotion. |
| C1-R8-04 | P0 | Candidate selection decision | Compare available R7 candidates and the no-change baseline against predeclared criteria; choose only candidates with supported scope, or document why none qualify. |
| C1-R8-05 | P1 | Specification ambiguity elimination | Identify remaining ambiguities in byte grammar, types and error behavior; publish minimal corrected specification and regression vectors without rewriting history. |
| C1-R8-06 | P1 | Exhaustive policy equivalence | Compare finite access-structure semantics, compiler output and alternate interpreter on all declared masks; independently derive expected truth tables. |
| C1-R8-07 | P1 | Compositional authorization proof | Check that composition of individually conforming paths preserves intended policy under explicitly stated assumptions; produce proof or counterexample. |
| C1-R8-08 | P1 | Canonical transcript injectivity | Analyze injectivity on a declared typed serialization domain separately from hash binding; verify boundaries and malformed synthetic encodings. |
| C1-R8-09 | P1 | Signature verification contract | Evaluate provider return codes, signature-length guards and malformed synthetic input distinctions; ensure error/unknown never becomes authorization. |
| C1-R8-10 | P1 | Commitment proof review | Audit exact claims, reductions and assumptions for the outer root and inner digest; identify weakest justified bound or explicitly leave quantitative strength indeterminate. |
| C1-R8-11 | P1 | Corruption and compromise model | Enumerate finite synthetic key-loss and corruption sets; derive minimal compromise conditions and correlated dependency limitations. |
| C1-R8-12 | P1 | Formal liveness versus safety | Separate authorization safety, availability and recovery; construct finite state histories and demonstrate which properties depend on fairness or timing assumptions. |
| C1-R8-13 | P1 | Atomic state invariants | Check candidate state transitions against declared conservation and single-consumption rules, including finite interleavings and invalid references. |
| C1-R8-14 | P1 | Version migration compatibility | Evaluate synthetic old/new specification interoperability and policy-preserving migration; reject ambiguous interpretation and downgrade. |
| C1-R8-15 | P1 | Resource amplification bounds | Quantify work under explicit small malformed-input and valid-input bounds; compare instrumentation with theoretical limits, not live systems. |
| C1-R8-16 | P1 | Byte and weight accounting reconciliation | Independently recompute hypothetical witness/transaction resource accounting from exact declared format; distinguish actual Bitcoin rules from research extensions. |
| C1-R8-17 | P1 | Quantum assumption sensitivity | Compare transparent symbolic resource scenarios from current primary research, vary fault-tolerance and oracle-cost assumptions; do not model attacks on real keys. |
| C1-R8-18 | P1 | Thermodynamic unit audit | Check dimensions and uncertainty in physical energy bounds; compare only qualified measurements, never identify minima with actual mining cost. |
| C1-R8-19 | P2 | Astronomical reference reproducibility | Cross-check pinned public ephemeris vectors and coordinate/time conventions, if data available; distinguish model error from measurement uncertainty. |
| C1-R8-20 | P2 | Relativistic clock uncertainty | Evaluate small clock-offset models and synthetic timestamp uncertainty; separate physical synchronization from Bitcoin consensus time. |
| C1-R8-21 | P1 | Numerical interval verification | Use exact or bounded interval arithmetic for representative physical and mathematical reference vectors; publish tolerances and failures. |
| C1-R8-22 | P1 | Cross-language canonical vectors | Replay shared byte and arithmetic vectors in qualified available runtimes; report exact results and tool provenance, without claiming external independence. |
| C1-R8-23 | P1 | Property-based test adequacy | Use seeded bounded synthetic generators and deliberate faults in lab-only functions to assess whether regression checks detect the known errors. |
| C1-R8-24 | P1 | Proof certificate qualification | If an already qualified proof checker exists, verify exact theorem and axioms against pinned code; otherwise record missing checker and manual proof status. |
| C1-R8-25 | P0 | Clean replay of solution candidates | Re-execute candidate commands from public artifacts in available isolated tools, compare invariant outputs and hashes, report environmental limits. |
| C1-R8-26 | P1 | Bitcoin integration gap closure | Reconcile candidate prerequisites against pinned primary BIPs and Core code; classify compatible, incompatible and not implemented; no consensus change. |
| C1-R8-27 | P0 | Publication completeness audit | Verify candidate source, test vectors, actual results, manifests and negative findings are accessible at exact public commits; append corrections where needed. |
| C1-R8-28 | P0 | Independent critique intake | Read actual external reviews and reproduction reports if present, reconcile disagreements and identify claims still lacking independent evidence. |
| C1-R8-29 | P0 | Release decision matrix | Compare retained, revised and rejected research solutions against all remaining gates; identify minimal next evidence required, no deployment authorization. |
| C1-R8-30 | P0 | Final consolidated determination | Publish claim-specific R3–R8 solution catalog, unresolved blockers and reproducibility map; stop after finite scope, no automatic additional series. |

## Evidence and publication

Before each run verify public repository identity and exact current HEAD, preceding evidence and current primary sources where material. Record question, assumptions, source versions, equations and units where applicable, actual code and commands, tool versions, expected/observed results, hashes where available, uncertainty, limitations and negative results. Distinguish manual proof, checked proof, finite tests, simulation, physical measurement and independent replication. Preserve R7's solution publication contract: publish supported safe defensive candidate solutions as well as negative results, with exact scope and test artifacts. Use additive versioned files under c1-pql-r8/round-NN/README.md and associated artifact directories. Preserve earlier evidence; no rewriting historical manifests. For public writes check additive diff and expected current HEAD, non-forced fast-forward and readback. 

Bounded offline synthetic research only; public non-personal reference data where applicable. No real wallets, assets, keys, live transactions, external targets, installation, rights changes, deployments, new consensus implementation, licensing changes or financial/legal actions without separate applicable authorization. No private information; no astrology-as-physics or predictable public signal as secret entropy. No claim of Bitcoin security improvement without evidence. Independent review, engineering and consensus gates remain separate. R8-30 is the new finite stopping point; no automatic continuation. All 30 R8 packages OPEN at publication.
