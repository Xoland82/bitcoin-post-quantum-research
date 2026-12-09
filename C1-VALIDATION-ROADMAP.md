# C1 validation chain — rounds C1-02 through C1-13

2026-12-09 | Baseline 962da7556602f30295273a6eac30721de19d631b. Remediation of the unresolved rounds 23–50, not replacement or expansion of the conditional 51–80 roadmap. Each round must document assumptions, sources, tests or proofs, counterexamples and limitations. A failed gate triggers revision or rejection. No live funds, deployment or autonomous execution.

| Round | Deliverable | Acceptance gate | Current disposition |
|---|---|---|---|
| C1-02 | Canonical complete policy opening and root reconstruction | No ambiguous or unauthorized opening within specified domain; independent parser evidence required | BOUNDED: executed fixture |
| C1-03 | Hybrid verifier interface and actual signatures | Both required checks and path enforced, fail closed; refine to real protocol | BOUNDED: executed fixture |
| C1-04 | Authenticated prevout and full transaction semantics | Coherent current view, exact signed semantics and provenance | OPEN |
| C1-05 | Commitment and signature security games | Explicit classical/QPT reduction, binding assumptions and quantified scope | OPEN |
| C1-06 | Machine-checkable invariants | Reproducible proof checker results; no hidden assumptions | OPEN / environment gate |
| C1-07 | Future consensus and witness specification | Complete rules, activation assumptions, no alternate bypass, resource bounds | OPEN |
| C1-08 | Matched resource measurements | Complete weight, CPU, memory and controlled worst-case comparison | OPEN |
| C1-09 | Isolated Bitcoin Core regtest | Actual candidate implementation, separate engineering authorization, node evidence | BLOCKED pending prerequisites |
| C1-10 | Recovery and migration | Verified availability, transition, cohort and finality obligations | OPEN |
| C1-11 | Interoperability and conformance | Independently implemented parser and verifier agreement | OPEN |
| C1-12 | External scientific review | Actual independent critique and reproduction | BLOCKED pending external evidence |
| C1-13 | Final scoped determination | Supported, rejected or indeterminate per claim; no predetermined success | OPEN |

C1-02 and C1-03 are investigated jointly in c1-validation-02-03/; remaining tasks are opened, not executed. The complete Bitcoin security claim remains indeterminate. No independent review inferred.
