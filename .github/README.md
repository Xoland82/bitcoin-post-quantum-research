# Bitcoin Post-Quantum Research

[Public research website](https://xoland82.github.io/bitcoin-post-quantum-research/) · [Independent review invitation](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/5)

**Exploratory research on post-quantum cryptography, mathematical authorization, formal verification and prospective Bitcoin consensus design.**

How can Bitcoin transaction authorization retain meaningful security guarantees across cryptographic migration, hybrid signatures and recovery paths? This public research collection investigates that question through explicit assumptions, finite models and reproducible offline laboratory artifacts.

[2-minute research brief (EN/DE)](../RESEARCH-BRIEF.md) · [Research index](../RESEARCH-INDEX.md) · [C1-PQL research artifact](../c1-pql-validation-r2/README.md) · [Independent review invitation](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/5) · [Contributing](../CONTRIBUTING.md)

## Scientific research principles

**Scientific quality before speed. Proof before claims. Viable solutions before mere theories.**

**Wissenschaftliche Qualität vor Geschwindigkeit. Beweise vor Behauptungen. Tragfähige Lösungen vor bloßen Theorien.**

Scientific value depends on verifiable findings and solutions, not the number of research rounds. Independent verification, falsification and negative results are welcome. [Read the full research principles (EN/DE)](../RESEARCH-PRINCIPLES.md).

**EVIDENCE FIRST · MATHEMATICS FIRST · PHYSICS FIRST · SCIENCE FIRST**

## Start here

| Research area | Evidence and status |
|---|---|
| Mathematical authorization and migration | [Historical rounds 01–12](../README.md) and [research index](../RESEARCH-INDEX.md) |
| Hybrid post-quantum verification | [Validation dossier 23–50](../validation-23-50/README.md): bounded offline evidence |
| C1-PQL policy language | [Language validation](../c1-language-validation/README.md): finite cross-language comparison and actual laboratory signature checks |
| Integrated synthetic policy and transaction model | [Revision 2](../c1-pql-validation-r2/README.md): reported 6,271 counted checks per run; zero reported mismatches in the specified fixture |
| Further research | [Thirty-round R3 roadmap](../C1-PQL-R3-ROADMAP.md): open, partial and blocked obligations explicitly tracked |

C1-PQL is a restricted experimental authorization notation, not a deployed Bitcoin scripting language. The work explores ML-DSA and SLH-DSA, binding of keys and authorization paths, recovery, resource bounds, and potential reuse of existing approaches such as Miniscript and Simplicity.

## Research progress — 10 December 2026

- [R3-09: quantum oracle model](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/a75095c2fe9eb6b34cee1b1a02d153832011207a/c1-pql-r3/round-09/README.md): conditional game specification, not a component security proof.
- [R3-10: conditional hybrid extraction and freshness](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/a75095c2fe9eb6b34cee1b1a02d153832011207a/c1-pql-r3/round-10): 19,200 finite model comparisons (15,360 path and 3,840 context checks), zero model deviations; 2,560 selected-edge cases without a fresh uncorrupted component despite not being fully corrupted. Not attack probabilities, cryptographic experiments or independent replication.
- R3-01 is recorded in its roadmap; R3-02–10 reports exist. The six roadmaps define 180 work packages; R4–R8 are plans, not completed research.

[R3 roadmap](../C1-PQL-R3-ROADMAP.md) · [R4 roadmap](../C1-PQL-R4-ROADMAP.md) · [R5 roadmap](../C1-PQL-R5-ROADMAP.md) · [R6 roadmap](../C1-PQL-R6-ROADMAP.md) · [R7 roadmap](../C1-PQL-R7-ROADMAP.md) · [R8 roadmap](../C1-PQL-R8-ROADMAP.md)

[Read the dedicated research note on hybrid signature authorization and message freshness](https://xoland82.github.io/bitcoin-post-quantum-research/research/authorization-freshness.html) — public HTML summary with pinned experimental artifacts and limitations.

## Independent review wanted

Cryptographers, mathematicians, formal-methods researchers and Bitcoin developers are invited to test the assumptions and reproduce the published artifacts. Start with [Issue #5](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/5), which identifies a pinned revision and concrete falsification questions.

Useful contributions include counterexamples, independently reproduced results, corrections to security arguments, prior-art references, and resource or consensus constraints. Negative results are welcome. See [review guidelines](../CONTRIBUTING.md).

## Reproduce and cite

- Inspect the selected experiment and its README before execution. Use a disposable offline environment and synthetic keys only.
- Follow the version-specific commands and hash checks in the experiment directory. Report the exact commit, tool versions, expected and observed behavior.
- For citations, use the repository title, exact commit and artifact path, with an access date. [Citation guidance](../CITATION.md) includes an example.

## What this research does not establish

No complete cryptographic security proof, machine-checked proof of the integrated candidate, actual Bitcoin consensus validation, independently authenticated real prevout, deployment readiness, or independent scientific endorsement is established by the published laboratory artifacts. Finite tests and same-author replay are not independent scientific replication. No demonstrated improvement to deployed Bitcoin security or novel cryptographic primitive is claimed.

The repository is a publicly accessible research collection; no new license grant is specified here. This is not a Bitcoin Core project, BIP submission, wallet or investment product.

Historical evidence remains preserved: the root [README](../README.md) and [SHA256SUMS](../SHA256SUMS) describe the original rounds 01–12 snapshot.

## Research manuscript (draft)

[Read the English C1-PQL manuscript draft](../research-paper/C1-PQL-MANUSCRIPT-DRAFT.md) — finite policy derivations, archived laboratory evidence, limitations and open validation questions. Not peer reviewed or formally submitted.

## Research infrastructure

[Research library](https://xoland82.github.io/bitcoin-post-quantum-research/research/index.html) · [German overview](https://xoland82.github.io/bitcoin-post-quantum-research/de/index.html) · [Atom feed](https://xoland82.github.io/bitcoin-post-quantum-research/feed.xml) · [Citation metadata](../CITATION.cff) · [Claim evidence](../CLAIM-EVIDENCE.md) · [Reproducibility](../REPRODUCIBILITY.md) · [Counterexamples](../COUNTEREXAMPLES.md) · [Security](../SECURITY.md) · [BRP-01 status](../BRP-01-STATUS.md).
