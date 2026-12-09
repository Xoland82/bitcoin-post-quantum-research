# Can Bitcoin authorization survive the failure of a cryptographic family?

**Bitcoin Post-Quantum Research — a concise research brief for developers, cryptographers and curious readers**

Research question: how can a prospective Bitcoin authorization policy express which combinations of cryptographic checks are allowed, while keeping recovery, migration and semantic transaction binding explicit?

## A small example

Imagine four key slots: A0 and A1 use one signature family, B0 and B1 another. A hypothetical policy accepts only the combinations selected by its owner. In the complete four-path example, an allowed path requires one successful check from each family.

```text
(A0 OR A1) AND (B0 OR B1)
```

This abstract policy tolerates the loss of any one slot in each family, assuming the remaining checks are available and correctly enforced. It also permits all four cross-family pairs. A more restrictive policy can reduce permitted combinations at the cost of availability. The example is a finite access structure, not a proof of cryptographic independence or security against a quantum adversary.

In a laboratory fixture, a pair of signatures may be individually valid and still be rejected because the corresponding path is not authorized. A verifier must bind its decision to the complete policy, the correct keys, the signed message and the relevant authenticated state.

## What has been tested?

The [pinned Revision 2 laboratory artifact](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3/c1-pql-validation-r2) reports:

- A four-slot, two-family policy model with 15 nonempty selectors.
- 6,271 counted checks per recorded run, zero reported mismatches in that fixture.
- Actual offline ML-DSA-65 and SLH-DSA-SHA2-192s signing and verification with generated laboratory keys.
- Bounded policy, synthetic commitment, transaction-field and signature rejection tests.

The [earlier cross-language evaluator](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/299075f0754f588974ddf517c6c0b4ec60666928/c1-language-validation) compares the finite Boolean evaluation in C and Python. It does not independently implement the entire cryptographic verifier in both languages.

None of this demonstrates an upgrade to Bitcoin, a complete post-quantum security proof, an authenticated Bitcoin prevout, consensus validation, deployment readiness or independent replication. Shared hash, encoding, verifier and state dependencies remain relevant. No new primitive or superiority over existing proposals is claimed.

## Help falsify the research

A useful contribution can be small: one reproducible discrepancy, one missing assumption, one better prior-art reference or one counterexample. Review [the exact artifact](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3/c1-pql-validation-r2) and report observations in [the independent review issue](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/5). Use the stated versions and inspect the source before running it in an isolated offline environment with synthetic data. Report the exact revision and evidence scope; do not use real wallets, keys or funds.

Explore [the full research index](RESEARCH-INDEX.md), [the R3 roadmap](C1-PQL-R3-ROADMAP.md) and [contribution guidance](CONTRIBUTING.md). References for prior art include [Miniscript (BIP 379)](https://github.com/bitcoin/bips/blob/master/bip-0379.md), [Simplicity](https://docs.simplicity-lang.org/), [NIST FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) and [NIST FIPS 205](https://csrc.nist.gov/pubs/fips/205/final). This is a scoped research introduction, not a literature survey or a protocol proposal.

## Deutsch — Kurzüberblick

Die Untersuchung fragt, wie mathematisch beschreibbare Autorisierungspfade und kryptografische Migration in einem möglichen zukünftigen Bitcoin-Protokoll zusammenwirken könnten. Der Laborprototyp verbindet eine eingeschränkte Policy-Sprache mit Post-Quantum-Signaturen und synthetischen Kontextdaten. Ein kryptografisch gültiger Pfad kann dennoch unautorisiert sein.

Die veröffentlichten Tests sind begrenzt und keine vollständige Sicherheitsgarantie. Formale Beweise, tatsächliche Bitcoin-Konsensvalidierung und unabhängige Reproduktion stehen aus. Fachliche Kritik und reproduzierbare Gegenbeispiele sind ausdrücklich willkommen: [Review-Issue #5](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/5).

This public research collection is not affiliated with Bitcoin Core. No new license grant or financial recommendation is made.
