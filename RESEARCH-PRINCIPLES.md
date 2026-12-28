# Scientific Research Principles / Wissenschaftliche Forschungsgrundsätze

Adopted 10 December 2026 · Public Bitcoin research · Methodological commitment, not a validation result.

## English

**Scientific quality before speed. Proof before claims. Viable solutions before mere theories.**

The scientific value of this research is determined not by the number of completed research rounds, but by the quality, validity, reproducibility and verifiability of its findings and solutions.

We welcome independent verification, falsification, mathematical counterexamples and the correction of our own hypotheses.

### Research practice

1. Prioritize rigor, correctness and proportionate validation over speed, throughput or test counts.
2. Distinguish hypotheses, observations, evidence, mathematical proofs, experiments, simulations, implementations and verified effects. Empirical claims require appropriate evidence; mathematical claims require valid reasoning under explicit assumptions. A finite test is not a universal proof, and a simulation is not a physical measurement.
3. Preserve negative results, counterexamples, contradictions, failed experiments and open questions. Correct earlier claims when stronger evidence warrants it.
4. Publish scientifically relevant findings and safe, scoped research solutions with exact source revisions, assumptions, derivations, code where applicable, actual test results, reproducibility instructions, limitations and artifact hashes where available. Label proposed, partially investigated, laboratory-validated, independently reproduced, rejected and indeterminate results distinctly.
5. Theoretical and exploratory research remain essential. Prefer justified, testable solutions to unsupported speculation; do not treat an untested design as a demonstrated solution.
6. Independent verification requires actual independent evidence. Same-author replay, publication or peer interest is not independent replication or endorsement.

This commitment does not establish improved Bitcoin security, a complete cryptographic proof, consensus compatibility, production readiness or peer review. It grants no new license, operational authority or permission for live-system testing. Existing scoped offline research boundaries and review requirements remain unchanged. See [contribution guidance](CONTRIBUTING.md).

**EVIDENCE FIRST · MATHEMATICS FIRST · PHYSICS FIRST · SCIENCE FIRST**

## Deutsch

**Wissenschaftliche Qualität vor Geschwindigkeit. Beweise vor Behauptungen. Tragfähige Lösungen vor bloßen Theorien.**

Nicht die Anzahl unserer Forschungsrunden entscheidet über den wissenschaftlichen Wert, sondern die Qualität der nachweisbaren Erkenntnisse und Lösungen.

Wir begrüßen unabhängige Überprüfungen, wissenschaftliche Widerlegungen, mathematische Gegenbeweise und die Korrektur unserer eigenen Hypothesen.

### Wissenschaftliche Arbeitsweise

1. Wissenschaftliche Sorgfalt, Korrektheit und angemessene Validierung haben Vorrang vor Geschwindigkeit, Durchsatz und Testanzahl.
2. Hypothesen, Beobachtungen, Evidenz, mathematische Beweise, Experimente, Simulationen, Implementierungen und nachgewiesene Wirkungen sind zu unterscheiden. Empirische Aussagen benötigen geeignete Evidenz; mathematische Aussagen benötigen gültige Herleitungen unter expliziten Annahmen. Endliche Tests sind keine universellen Beweise; Simulationen sind keine physikalischen Messungen.
3. Negative Ergebnisse, Gegenbeweise, Widersprüche, fehlgeschlagene Experimente und offene Fragen bleiben erhalten. Frühere Aussagen werden bei stärkerer Evidenz korrigiert.
4. Wissenschaftlich relevante Erkenntnisse und sicher publizierbare, klar abgegrenzte Forschungslösungen werden mit exakten Quellenrevisionen, Annahmen, Herleitungen, gegebenenfalls Code, tatsächlich erzielten Testergebnissen, Reproduktionsanleitungen, Grenzen und verfügbaren Prüfsummen veröffentlicht. Vorgeschlagene, teilweise untersuchte, im Labor validierte, unabhängig reproduzierte, widerlegte und unbestimmte Ergebnisse werden getrennt gekennzeichnet.
5. Theoretische und explorative Forschung bleiben unverzichtbar. Begründete, überprüfbare Lösungen haben Vorrang vor unbelegter Spekulation; ein ungetesteter Entwurf ist keine nachgewiesene Lösung.
6. Unabhängige Überprüfung erfordert tatsächliche unabhängige Evidenz. Wiederholung durch dieselben Autoren, Veröffentlichung oder fachliches Interesse sind keine unabhängige Replikation oder Bestätigung.

Diese Selbstverpflichtung belegt weder eine Verbesserung der Bitcoin-Sicherheit noch einen vollständigen kryptografischen Beweis, Konsenskompatibilität, Produktionsreife oder Peer Review. Sie gewährt keine neue Lizenz, operative Befugnis oder Erlaubnis für Tests an Live-Systemen. Bestehende Forschungsgrenzen und Überprüfungsanforderungen bleiben unverändert. Siehe [Beitragsrichtlinien](CONTRIBUTING.md).

**EVIDENCE FIRST · MATHEMATICS FIRST · PHYSICS FIRST · SCIENCE FIRST**


Founder-directed internal architecture rule; subject to existing admission and review gates.


## Architecture principle - no competing parallel architecture (2026-12-28)

Reuse and evolve the existing canonical architecture. Before introducing a component, identify its current owner, interfaces, dependencies, evidence and gaps. Prefer REUSE -> EXTEND -> HARDEN -> CORRECT -> REVALIDATE. Do not introduce duplicate engines, registries, governance structures or competing production implementations. Replacement requires documented evidence that evolution is insufficient, an approved migration and retirement plan, regression and security validation, and applicable human authorization. Isolated experiments, independent replication, test doubles and necessary redundancy remain permissible when explicitly scoped and not promoted into competing canonical architectures. Preserve existing security, consent, IP and release gates. Documentation is not proof of enforcement.
