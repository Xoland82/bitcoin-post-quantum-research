# Bitcoin post-quantum research — public research communication and discussion

Date: 2026-12-10  
Status: PUBLIC EXPLORATORY RESEARCH COMMUNICATION — NOT PEER REVIEWED  
Evidence snapshot: `3711e0225facdca677f83a714bab25b15ae04588`  
Scope: documentation and public scientific discussion; no new experiments, implementation, BIP submission, or deployment.

## Public discussion version (English)

### Bitcoin Post-Quantum Security — Beyond Signature Replacement

One of the fundamental questions in post-quantum Bitcoin research is whether replacing quantum-vulnerable signatures is sufficient to preserve the security of an entire transaction authorization architecture.

Our ongoing research investigates hybrid authorization models involving ML-DSA-65 and SLH-DSA-SHA2-192s, including mathematical policy structures, dependency diversity, transaction binding, message freshness and recovery mechanisms.

A particularly interesting finding is that the presence of uncompromised signing components alone does not guarantee message freshness or complete authorization security.

Our bounded research includes:

- 6,271 recorded checks per run across three same-author laboratory runs.
- 19,200 finite model comparisons with zero observed mismatches.
- 2,560 selected-edge cases demonstrating the limitations of relying solely on uncompromised signing components when prior-message queries are considered.

These findings are restricted to their respective experimental and mathematical assumptions. They do not establish Bitcoin consensus compatibility, complete cryptographic security or quantum resistance in production.

The central scientific question is:

How can prospective post-quantum Bitcoin authorization architectures preserve security across every enabled authorization path while maintaining transaction integrity, recoverability, decentralization and economically viable validation?

We welcome critical perspectives from Bitcoin developers, mathematicians, cryptographers and researchers, particularly regarding formal security reductions, transaction semantics and independent reproducibility.

The objective is not to claim that Bitcoin's quantum-security challenges have been solved, but to determine which solutions can withstand rigorous mathematical and scientific examination.

## German discussion version

### Bitcoin-Post-Quanten-Sicherheit — mehr als der Austausch von Signaturen

Reicht es aus, quantenverwundbare Signaturverfahren zu ersetzen, um eine vollständige Bitcoin-Transaktionsautorisierung abzusichern?

Die laufende Forschung untersucht hybride Autorisierungsmodelle mit ML-DSA-65 und SLH-DSA-SHA2-192s sowie mathematische Policies, Abhängigkeitsdiversität, Transaktionsbindung, Nachrichtenfrische und Wiederherstellung.

Die Anwesenheit nicht kompromittierter Signaturkomponenten allein gewährleistet weder Nachrichtenfrische noch vollständige Autorisierungssicherheit. Dokumentiert sind 6.271 gezählte Prüfungen je R2-Lauf in drei Läufen derselben Autorenschaft sowie 19.200 finite R3-10-Modellvergleiche ohne beobachtete Abweichung. In 2.560 ausgewählten Pfadfällen fehlte trotz nicht vollständig kompromittiertem Pfad eine frische, unkompromittierte Komponente aufgrund früherer Signaturanfragen für dieselbe Nachricht.

Die Ergebnisse gelten ausschließlich innerhalb ihrer jeweiligen Modell- und Versuchsgrenzen. Ein vollständiger kryptografischer Sicherheitsbeweis, unabhängige Reproduktion und Bitcoin-Konsensvalidierung stehen aus.

Wie lassen sich alle aktivierten Autorisierungspfade absichern, ohne Transaktionsintegrität, Wiederherstellbarkeit, Dezentralisierung und wirtschaftlich tragfähige Validierung aus dem Blick zu verlieren? Reproduzierbare Gegenbeispiele und unabhängige fachliche Kritik sind ausdrücklich willkommen.

## Evidence and scientific qualification

| Claim | Evidence | Limitation |
|---|---|---|
| 6,271 comparisons/checks per run; three same-author R2 runs | [R2 report](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/3711e0225facdca677f83a714bab25b15ae04588/c1-pql-validation-r2/README.md) | Restricted synthetic fixture; structural and signature checks are not equivalent; no independent replay established. |
| 19,200 finite model comparisons; zero mismatches | [R3-10 report](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/3711e0225facdca677f83a714bab25b15ae04588/c1-pql-r3/round-10/README.md), [recorded result](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/3711e0225facdca677f83a714bab25b15ae04588/c1-pql-r3/round-10/result.json) | 15,360 path and 3,840 context comparisons; related same-author Boolean formulations, not cryptographic trials. |
| 2,560 selected-edge cases | R3-10 report and recorded result above | Within 8,192 selected-edge cases; paths are not fully corrupted but lack a fresh uncorrupted component due to prior-message queries. Counts are not empirical risk probabilities. |
| Conditional security reduction | R3-10 report above | Manual argument with explicit simulation and shared-protocol premises; no machine-checked proof or numerical primitive security bound. |
| Research documentation, citation and public infrastructure | [Research library](https://xoland82.github.io/bitcoin-post-quantum-research/research/), [citation](../CITATION.md), [claim–evidence register](../CLAIM-EVIDENCE.md) | Public documentation is not independent validation or peer review. |

In the finite model, for selected edges E, static corruption set C and slots Q(M) previously queried on the exact message M, every selected edge has a fresh uncorrupted component iff no selected edge is contained in C union Q(M). This is a set-theoretic condition; the conditional cryptographic extraction argument requires additional premises.

The reported observations were read at the pinned remote commit. No fresh execution or independent reproduction was performed in preparing this communication. No security improvement for deployed Bitcoin, new primitive, measured quantum risk, or consensus compatibility is claimed.

## Original general-purpose announcement (archival submitted draft)

The following preserves the supplied announcement for communication provenance. Its statements about 180 work packages, deployment status, ORCID records and infrastructure are author-reported in this draft; they were not comprehensively re-audited for this communication. The pinned evidence table above governs the narrower scientific claims. ORCID records are not peer-reviewed publications merely because listed there.

> BITCOIN POST-QUANTUM RESEARCH — FROM HYPOTHESIS TO VERIFIABLE SCIENCE
>
> Our independent research initiative is progressing towards a structured, transparent and reproducible scientific investigation of prospective post-quantum Bitcoin authorization architectures.
>
> Our objective is not to claim that we have solved Bitcoin’s quantum-security challenges, but to investigate which mathematical, cryptographic and technical solutions can withstand rigorous verification, falsification and independent scientific review.
>
> Current research and infrastructure milestones:
>
> ▪ Mathematical authorization models and hybrid signature architectures involving ML-DSA-65 and SLH-DSA-SHA2-192s.
>
> ▪ Bounded laboratory validation recording 6,271 checks per run across three same-author runs.
>
> ▪ A conditional mathematical security reduction supported by 19,200 finite model comparisons, with zero observed model-check deviations.
>
> ▪ Identification of 2,560 selected-edge cases demonstrating why uncompromised signing components alone do not guarantee message freshness.
>
> ▪ 180 defined research work packages covering cryptography, mathematics, quantum computing, physics, astronomy, formal verification and software engineering.
>
> ▪ Public research documentation, executable experimental code, counterexamples, reproducibility registers, claim-evidence matrices and historical SHA-256 integrity verification.
>
> ▪ Automated publication quality checks and successful GitHub Pages deployments.
>
> ▪ Registered ORCID research identity with two publicly listed, self-entered scientific research reports.
>
> Our scientific infrastructure now includes standardized citation metadata, BibTeX references, bilingual research pages, a research library and an Atom publication feed.
>
> Every meaningful finding matters — including failed experiments, contradictory evidence, mathematical counterexamples and the rejection of our own hypotheses.
>
> Our scientific principles:
>
> Scientific quality before speed.
> Proof before claims.
> Viable solutions before mere theories.
>
> The scientific value of research is determined not by the number of completed research rounds, but by the quality, validity, reproducibility and verifiability of its findings and solutions.
>
> Independent replication, comprehensive cryptographic proofs, peer review and Bitcoin consensus validation remain open scientific objectives.
>
> We invite mathematicians, physicists, cryptographers, Bitcoin developers and formal verification researchers to examine, challenge and independently reproduce our findings.
>
> Research website: https://xoland82.github.io/bitcoin-post-quantum-research/
>
> Scientific repository: https://github.com/Xoland82/bitcoin-post-quantum-research
>
> ORCID: https://orcid.org/0009-0004-7754-2251
>
> EVIDENCE FIRST · MATHEMATICS FIRST · PHYSICS FIRST · SCIENCE FIRST
>
> #Bitcoin #PostQuantumCryptography #QuantumComputing #Mathematics #Physics #Cryptography #FormalVerification #OpenScience #Cybersecurity #ScientificResearch

## Publication and community boundaries

- Repository publication of this note was explicitly requested by the founder on 2026-12-10.
- For moderated communities, prioritize substantive technical discussion. Where self-promotion, spam and irrelevant links are prohibited, do not distribute the promotional announcement; use the link-free discussion version only if permitted. Obtain moderator approval before adding project links or posting if classification is unclear.
- No Facebook membership, approval, posting, or external engagement is asserted. No membership screenshots or application data are included.
- The existing [research note on authorization and freshness](https://xoland82.github.io/bitcoin-post-quantum-research/research/authorization-freshness.html) remains the scientific web reference; this note is a communication artifact, not a replacement.
- See [research principles](../RESEARCH-PRINCIPLES.md), [reproducibility](../REPRODUCIBILITY.md) and [contributor attribution and AI assistance](CONTRIBUTOR-ATTRIBUTION-20261210.md). This communication was drafted with ChatGPT assistance. No new license grant or institutional affiliation is asserted.
