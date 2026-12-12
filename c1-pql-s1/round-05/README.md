# C1-S1-05 — Typed verifier boundary and witness non-authority

2026-12-12 | BOUNDED FINITE VALIDATION | public Bitcoin research only | acquisition baseline `0ce9dd626e42a7fb5c604e277a43f92133476089`.

## Question and scope

The [S1 roadmap](../../C1-PQL-S1-ROADMAP.md) requires VALID / INVALID / ERROR / UNKNOWN semantics and rejection of witness-supplied verdicts. [S1-01](../round-01/README.md), [S1-02](../round-02/README.md), [S1-03](../round-03/README.md), [S1-04](../round-04/README.md) and [R3-10](../../c1-pql-r3/round-10/README.md) were read at the acquisition revision. Their trusted verifier premise is refined here, not independently reproduced or replaced. No actual signature verification, consensus rule, transaction, key, wallet, network or operational attack is modeled.

## Candidate solution and conditional argument

Use four explicit verifier verdicts. Only a stipulated trusted channel supplying a typed verdict bound to exactly the requested context, epoch and request may determine that verdict; otherwise return UNKNOWN. A witness-supplied verdict is untrusted metadata and never confers eligibility. A VALID verifier verdict is not authorization: separately stipulated CURRENT authority is mandatory for eligibility to enter a subsequent atomic authorization check. INVALID, ERROR and UNKNOWN are not eligible. Missing or malformed verifier status is UNKNOWN, not a cryptographic invalidity claim. A valid verdict can remain VALID with revoked authority while eligibility is false.

By inspection of this finite rule, eligibility implies trusted provenance, matching tuple, VALID and CURRENT authority. Since the witness input is not used by the unmutated candidate, changing it cannot change the result. Trust, authoritative current state, tuple identity and separation of channels are assumptions; they are not established by this model. The candidate is a synthetic reference predicate, not a parser, authentication mechanism, final authorization, consumption or observed effect.

## Executed finite experiment

[experiment.js](experiment.js) and [result.json](result.json). Exact function executed in an isolated ECMAScript tool, runtime version not exposed, twice per verification pass with identical serialized outputs. Standalone replay: `node experiment.js`; Node CLI was not executed in this session. Oracle: separately enumerated permitted relation, with shared authorship and assumptions. 8 request tuples × 8 receipt tuples × 6 receipt states × 3 provenance states × 3 authority states × 5 witness claims = 17,280 enumeration cases (including intentionally repeated absent-receipt representations). No statistical frequency interpretation.

| Measurement | Observed |
|---|---:|
| Compared cases | 17,280 |
| Oracle discrepancies | 0 |
| Eligible for subsequent atomic check | 40 |
| Witness-claim changes affecting verdict or eligibility | 0 |
| Targeted controls | 13 (1 eligible, 12 not eligible) |
| Deliberate defective variants detected | 5/5 |

| Deliberate weakened rule | Incorrect eligibility cases |
|---|---:|
| Trust witness VALID | 1,144 |
| Treat ERROR as VALID | 40 |
| Treat UNKNOWN as VALID | 5,640 |
| Ignore binding | 280 |
| Ignore current authority | 80 |

All mutant mismatch counts and first counterexamples are retained in the JSON. They are model-level counterexamples, not real system vulnerabilities. The candidate and oracle have common authorship; replay is not independent replication. This report does not establish a new cryptographic theorem or actual Bitcoin security improvement.

## Research transfer and limits

For prospective defensive Bitcoin authorization research, preserve typed verifier evidence, trusted source, precise binding and separate current-state authority. Keep failure/unknown distinct from invalid and do not let an external assertion replace a verifier result. The atomic admission/consumption and recovery obligations in S1-03/04 remain separate; compose only after S1-06 canonical context and S1-07 all-path checks, then S1-08. No production code, protocol compatibility, adoption, formal release, DOI, peer review or license grant. Original synthetic experiment with AI assistance; contributor roles and independent review remain open. No private research or proprietary material included.
