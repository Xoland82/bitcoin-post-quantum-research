# Restricted Cross-Family Authorization Policies for Prospective Post-Quantum Bitcoin Designs

## C1-PQL: mathematical properties, bounded laboratory validation and open proof obligations

**Manuscript draft 0.1 · 9 December 2026 · Public exploratory research · NOT PEER REVIEWED**

Repository: [Bitcoin Post-Quantum Research](https://github.com/Xoland82/bitcoin-post-quantum-research). Evidence snapshot: [`f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3`](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3/c1-pql-validation-r2). Authorship, contributor attribution, publication venue and licensing terms for a formal submission remain to be resolved. This draft is not a BIP, a deployed Bitcoin change, a journal publication, a novel primitive claim or a recommendation to use real funds.

## Abstract

We investigate a restricted declarative policy notation for prospective Bitcoin transaction authorization involving two signature families. The finite policy selects a nonempty subset of four cross-family key pairs. Within this model, acceptance is monotone in the verified evidence bits for a fixed context; every satisfying assignment includes both families. The minimum slot-loss cut is a graph vertex-cover number. Seven of the fifteen policies retain a path under every single-slot loss, and only the complete four-edge policy retains a path under every combination of one slot lost from each family. A synthetic laboratory fixture combines policy opening, experimental Merkle commitment, a fixed transaction record and actual ML-DSA-65 / SLH-DSA-SHA2-192s verification. The archived results report 6,271 counted checks per run with zero mismatches, including separately verified signatures for a disallowed pair that the policy guard rejects. Three same-author runs are reported to reproduce the result summaries. These observations support bounded functional properties, not consensus compatibility or a complete cryptographic security proof. Authenticated ledger state, refinement, resource bounds, formal proof checking and independent reproduction remain open.

Keywords: Bitcoin; post-quantum cryptography; hybrid signatures; monotone access structures; authorization; formal verification; reproducibility.

## 1. Research question and scope

Can a small, precisely specified authorization policy make cross-family constraints and recovery tradeoffs explicit, and can these constraints be connected to cryptographic evidence without confusing signature validity with permission to spend?

The experiment uses four fixed slots, synthetic state and generated laboratory keys. It neither models the full Bitcoin transaction grammar nor introduces deployed consensus semantics. The term family denotes an assigned signature algorithm family; it does not assert independent implementations, independent key custody or independent failure probabilities. C1-PQL is a working research notation. Scientific novelty has not been determined.

The contribution considered here is the precise combination and examination of existing mathematical and cryptographic concepts within a bounded fixture. The mathematical observations are elementary and are not claimed as original theorems.

## 2. Finite policy semantics

Let A = {a0,a1}, B = {b0,b1}, E = A × B. Choose a nonempty S ⊆ E. Let v ∈ {0,1}⁴ denote verified evidence in one fixed context. Define:

```text
P_S(v) = OR over (a,b) in S of (v_a AND v_b).
```

The sixteen evidence masks and fifteen nonempty selectors form a finite domain of 240 policy/evidence combinations. The full policy is (a0 OR a1) AND (b0 OR b1).

**Proposition 1 (family necessity).** P_S(v)=1 implies at least one true slot in each family. Proof: a true disjunction contains a true cross-family conjunction.

**Proposition 2 (monotonicity).** For componentwise v ≤ w, P_S(v) ≤ P_S(w). Proof: any selected edge true under v is also true under w. This proposition assumes unchanged policy, keys, message and reference context; it does not imply monotone acceptance across policy changes, revocation or chain-state transitions.

**Proposition 3 (minimal satisfying assignments).** Under inclusion, the minimal satisfying slot sets are exactly the selected edges. Proof: every satisfying set contains a selected edge; each edge is sufficient and neither singleton endpoint suffices. Distinct selectors therefore describe distinct Boolean functions, since an assignment containing just the endpoints of an edge distinguishes its inclusion from exclusion.

**Proposition 4 (loss cut).** For loss set L, authorization remains possible with all surviving slots available iff some selected edge is disjoint from L. Equivalently, loss blocks every path iff L is a vertex cover of the selected bipartite graph. This is an availability statement, not a probability of forgery.

For the four-slot graph, minimum loss-cut size is two precisely when two disjoint edges exist. If there are no disjoint edges, every edge shares a common endpoint (a nonempty bipartite graph with pairwise intersecting edges is a star); loss of that endpoint blocks all paths. If disjoint edges exist, at least two slots must be lost, while removing all of A always blocks authorization. There are two selectors consisting of a disjoint two-edge matching, four three-edge selectors and one four-edge selector. Hence seven of fifteen tolerate any single-slot loss. If one slot in each family is lost, precisely one cross-family pair remains; all four possible surviving pairs must be enabled to tolerate every such loss. Only S=E satisfies this requirement.

These are paper-level finite-domain derivations, not machine-checked proof artifacts. More authorized pairs may increase exposure under particular compromise models. Availability and resistance to unauthorized acceptance must be analyzed separately.

## 3. From abstract checks to laboratory verification

Revision 2 uses a canonical fixed-size policy opening for the defined slot domain, an inner digest formed with SHA-384 and SHAKE256 and an experimental SHA-256 tagged tree over selected paths. The tree format and odd-leaf handling are laboratory conventions, not Bitcoin Taproot/P2MR commitments. A fixed synthetic record binds a network label, version, epoch, outpoint-like identifier, amount, sequence, destination, output amount and locktime. Encoding fields is not equivalent to implementing their Bitcoin consensus semantics.

The verifier rejects an unselected path, invalid encoding or an inconsistent supplied state reference, and requires verification of both corresponding signatures on a message binding the root, path and synthetic record. The local state mapping and current epoch are trusted inputs, not verified ledger state. Signature evidence must originate from actual verification under the bound keys and message, not a witness-provided Boolean.

A complete tree-opening check is not sufficient if another enabled spending mechanism can bypass the policy. Consensus enforcement, all-path coverage and authenticated state are therefore separate proof obligations.

## 4. Experimental evidence and method

Evidence is taken from the versioned public files in [Revision 2](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3/c1-pql-validation-r2), not from a new experiment conducted for this manuscript. Reported environment: Python 3.13.5, OpenSSL 3.5.5 default provider. FIPS module validation is not established.

| Counted category | Checks per reported run |
|---|---:|
| Finite policy, family necessity and recovery complement | 720 |
| Monotonicity | 1,215 |
| Key encoding | 4 |
| Policy opening roundtrip | 15 |
| Pairwise distinct roots for one generated key set | 105 |
| Strict policy opening prefix rejection | 4,024 |
| Strict synthetic transaction prefix rejection | 105 |
| Valid paths | 4 |
| Negative controls across valid paths | 76 |
| Individual verification of disallowed-pair signatures | 2 |
| Disallowed-pair policy rejection | 1 |
| Total | 6,271 |

The archived result reports zero counted mismatches. The README reports three complete runs with matching summary bytes and fresh keys, not matching cryptographic vectors. The signature tests cover selected fixtures, while other selectors receive structural checks. Negative controls may be rejected before cryptographic verification. Root inequalities over the sampled key set do not prove collision resistance. Prefix rejection does not establish general parser safety.

The [earlier C/Python evaluator](https://github.com/Xoland82/bitcoin-post-quantum-research/tree/299075f0754f588974ddf517c6c0b4ec60666928/c1-language-validation) provides finite cross-language evidence for Boolean evaluation, not independent authorship or two independent full cryptographic implementations.

Reported raw signatures total 19,533 bytes; the laboratory opening is 4,024 bytes and the synthetic record 105 bytes. These are not a complete Bitcoin witness size, weight, CPU benchmark or worst-case verifier budget. No deployed node execution is represented.

## 5. Conditional security argument and falsifiers

Suppose a fixed corrupted-slot set contains no selected edge. Assume correct all-path enforcement, exact message/key/algorithm/path binding, commitment binding, authenticated fresh state and a suitable signing-query freshness definition. Every accepted selected edge then contains at least one uncorrupted slot. Acceptance of an unauthorized fresh message would require a failure of a shared premise or a successful forgery under at least one surviving required check.

This is a conditional implication, not a complete game-based reduction. It does not specify quantum query access, adaptive corruption, signing-history equivalence, quantitative advantage loss or bounds on common-mode failures. Compression through a shared 32-byte root does not preserve the security strength of a longer internal digest merely by construction.

Potential falsifiers include unauthorized alternate-path acceptance, ambiguous opening or serialization, a reference/state mismatch accepted by the verifier, a freshness counterexample, divergence between independently implemented parsers, a proof obligation that fails under an admitted adversary model, or a consensus/resource constraint that makes the proposed mapping infeasible.

## 6. Related work and open validation

The existing research record identifies Miniscript, Simplicity, Bitcoin witness and Taproot proposals, post-quantum Bitcoin proposals and standardized signatures as comparison inputs. The following locators are inherited research references, not a new exhaustive literature search or an assertion of current proposal status. Recheck exact revisions and normative scope before submission:

- [BIP 379 — Miniscript](https://github.com/bitcoin/bips/blob/master/bip-0379.md)
- [Simplicity documentation](https://docs.simplicity-lang.org/)
- [Pinned Bitcoin BIPs research baseline](https://github.com/bitcoin/bips/tree/c1adae92e056679a24d0849d46a9909e5f3cbf93), including BIPs 141, 341, 342 and 360
- [NIST FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) and [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

Reuse or extension of existing policy representations should be examined before proposing a new execution language. A restricted policy notation cannot introduce cryptographic verification into existing consensus by syntax alone. Comparative superiority and novelty remain unknown.

Outstanding work: canonical transaction semantics and authenticated prevout resolution; security games and quantitative reductions; machine-checked invariants and implementation refinement; all-path consensus and resource rules; qualified isolated node environment and separately authorized integration; independent reproduction and external critique. The [R3 roadmap](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3/C1-PQL-R3-ROADMAP.md) identifies thirty research tasks. It is not evidence that these tasks have all been executed.

## 7. Reproduction and data availability

Inspect the pinned source before execution. Use an isolated offline research environment with temporary synthetic keys only and the stated tool versions. In the exact Revision 2 directory, the published reproduction instructions are:

```sh
sha256sum -c SHA256SUMS
python check.py > fresh.json
cmp fresh.json result.json
python policy_analysis.py > fresh-policy.json
cmp fresh-policy.json policy_analysis.json
```

The [manifest](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3/c1-pql-validation-r2/SHA256SUMS), [result](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3/c1-pql-validation-r2/result.json) and [policy analysis](https://github.com/Xoland82/bitcoin-post-quantum-research/blob/f64a6d590c8f2e5be0f52ca4e4ea65da9fcff6f3/c1-pql-validation-r2/policy_analysis.json) are versioned evidence artifacts. Matching summaries establish only reproducibility under the tested conditions; independent replication is not established. The manuscript has not rerun these experiments or independently checked the artifact hashes. No new license grant is made.

Report a scoped counterexample or independently reproduced result in [the review invitation](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/5), recording the exact commit, environment, methods, expected and observed behavior, and limitations.

## 8. Conclusion

The finite policy semantics supports family necessity, monotonicity and a precise abstract availability tradeoff. The laboratory artifacts provide bounded evidence that selected cross-family authorization and actual signature verification can be combined in a synthetic setting. The applied Bitcoin security determination remains INDETERMINATE. This manuscript invites falsification, comparison and independent reproduction rather than endorsing a deployment.

**Editorial status:** first research manuscript draft; no journal submission, DOI, peer review, claim of consensus validation, new primitive or improved deployed Bitcoin security.
