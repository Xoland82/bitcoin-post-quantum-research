# Scientific review and contributions

Thank you for examining this public Bitcoin post-quantum research collection. We particularly welcome falsifiable criticism and independent reproduction. No endorsement is expected.

## Scientific research principles

**Scientific quality before speed. Proof before claims. Viable solutions before mere theories.**

Follow the [scientific research principles (EN/DE)](RESEARCH-PRINCIPLES.md): preserve negative findings and counterexamples, distinguish hypotheses from demonstrated solutions, and report actual evidence and limitations. Theoretical research is welcome; no finite test or same-author replay substitutes for a proof or independent replication.

## Review workflow

1. Select a research claim or artifact from [the research index](RESEARCH-INDEX.md).
2. Record an immutable commit SHA and file path. Check existing issues before opening a new one.
3. For Revision 2, start with [the independent review invitation](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/5). Use the [review issue template](.github/ISSUE_TEMPLATE/scientific-review.md) for a distinct finding.
4. State assumptions, method, exact software versions, expected and observed results, relevant primary sources and limitations. Separate an actual test from an analytical argument or hypothesis.
5. Where appropriate, include a minimal synthetic counterexample or reproducible command sequence. Do not send sensitive inputs.

## Review priorities

- Correctness of authorization semantics and full enabled-path enforcement.
- Key, algorithm, policy, transaction and state binding; common cryptographic dependencies.
- Validity and scope of classical and quantum security arguments.
- Consensus compatibility, resource limits, recovery and migration.
- Prior art, possible simplifications and independent reproduction.

Please inspect any research code before execution. Use an isolated offline environment, synthetic data and temporary laboratory keys. Never use real wallet material, live funds, credentials, personal information or external targets. Do not test unrelated systems or publish actionable exploitation details about live systems here.

Respectful, technical disagreement is encouraged. No personal attacks, promotional spam, fabricated results or requests for coordinated stars. A submitted comment, pull request or fork is not proof of correctness or endorsement. Review outcomes should be linked to verifiable evidence. Existing copyright and licensing terms are not changed by this guide; no contribution license or transfer is implied here. Do not submit material you lack permission to disclose.
