# C1-L01 — mathematical authorization language, revision 0

2026-12-09 | Working name: C1-PQL (Post-Quantum Policy Language). Exploratory DSL, not an assigned Bitcoin opcode, BIP, VM or deployment proposal. Naming is provisional; novelty and name availability not established.

## Prior art and scope

Bitcoin Script already expresses spending conditions; BIP 379 Miniscript provides structured composition and static analysis; Simplicity is a typed functional alternative with formal semantics and resource analysis. C1-PQL is deliberately much narrower: a small authorization policy notation with mandatory cross-family pairs and finite semantics. Prefer using or extending existing languages if they satisfy the requirements. No need for a new general-purpose language has been demonstrated.
Scoped source review 2026-12-09:
- https://bitcoin.org/bip/379/
- https://docs.simplicity-lang.org/
- https://simplicity-lang.org/
- https://github.com/BlockstreamResearch/simplicity
- https://bitcoin.org/bip/360/ (draft P2MR; not activated PQ verification).
No full source audit or proof of novelty. A compiler to existing Script cannot make unsupported PQ signatures consensus-valid. A future native verifier or language extension requires separately specified and adopted rules.

## Grammar and mathematical semantics

The entire revision-0 source grammar is: literal "require " followed by one to four distinct terms separated by "|"; each term is one of A0&B0, A0&B1, A1&B0, A1&B1. There are no variables beyond the four named slots, loops, recursion, negation, mutable state, arbitrary functions, I/O or general-purpose arithmetic. Term order is semantically irrelevant. All other source forms are rejected. The compiler emits a fixed 4-byte research encoding: ASCII PQ, version byte 1, nonzero four-bit selector (1..15). It is not Bitcoin wire format or a signature/key commitment.

For nonempty S subset of {0,1} x {0,1}, and v=(a0,a1,b0,b1) in {0,1}^4, define P_S(v)=OR over (i,j) in S of (a_i AND b_j). Each v bit represents a trusted verifier's successful check of a committed key, required algorithm and exact shared authorized message under the same context. It is not an untrusted witness assertion. For now the inputs are synthetic booleans. Distinct slot families and algorithm correctness, key binding, common-message semantics, reference state and honest issuance must be established separately.

If P_S(v)=1, some selected pair has both bits true, so at least one A and one B bit is true. Every strict subset of one family alone fails. P_S is monotone in v. Different nonempty S yield distinct truth functions: a valuation with exactly the two bits of a pair set isolates membership of that pair in S. Hence 2^4-1=15 distinct nonempty policies. Reordering source terms does not change the selector. The fixed evaluator uses four pair ANDs, four selector ANDs and three ORs (11 abstract Boolean gates, not CPU instructions, signature checks, consensus cost or constant-time assurance). Termination follows from fixed finite evaluation. The compiler and evaluator intentionally do not process real signatures. An actual verifier could validate selected pairs rather than four signatures, but must preserve semantics under a precisely defined witness interface; this optimization is not established by this test.

## Executed finite test

Python 3.13.5 standard library. All 64 ordered nonempty distinct-term source variants (4+12+24+24), 15 canonical programs, 1024 source-oracle versus bytecode evaluator comparisons over all 16 boolean valuations per variant; mandatory family property also checked. All 256 selector byte values tested; 241 invalid values rejected; 11 invalid source examples rejected. No assertion mismatch; two executions produced byte-identical result JSON. Same-author finite reference and implementation; no independent parser, actual signature verification, formal proof checker, malformed bytecode fuzzing, resource measurements, keys, wallets, live funds or Bitcoin runtime. The four-byte encoding carries only the policy selector, not keys, signatures or transaction data. Run python check.py, compare stdout with result.json and verify SHA256SUMS.

## Follow-on research gates (additive C1-06/07/08 work, not new independent architecture)

| Round | Deliverable | Acceptance |
|---|---|---|
| C1-L01 | Finite grammar, denotational semantics and executable compiler/evaluator | BOUNDED: executed finite checks |
| C1-L02 | Typed verification evidence and exact message/slot binding | No untrusted Boolean can substitute for verification; integrate C1-02–05 |
| C1-L03 | Formal semantics and proof artifacts | Checked compiler equivalence, termination, mandatory-family invariant and explicit assumptions |
| C1-L04 | Canonical bytecode, parser and independent implementation | Exact conformance, malformed inputs rejected, no ambiguous semantics |
| C1-L05 | Resource and cost semantics | Matched comparison with Miniscript/Simplicity and future native checks; worst-case validation bounded |
| C1-L06 | Bitcoin integration decision | Reuse/extend/replace only on evidence; exact candidate consensus rules and isolation before regtest |
| C1-L07 | Independent review and scoped determination | Actual reproduction and critique; reject/indeterminate accepted outcomes |

L02–L07 are opened, not executed. C1-09 regtest and C1-12 external review remain gated, as do rounds 51–80. No license grant, adoption, improved Bitcoin security or novel programming-language claim. Preserve C1 as the existing research line. No real funds or deployment.
