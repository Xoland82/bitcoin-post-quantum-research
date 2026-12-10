# G1 supplementary checkpoint — domain-aware observation bounds for post-quantum migration
2026-12-11 | Public exploratory research | exact acquisition baseline `28b522130c8c6828ee0591c3403c32b2d8541bbf` | BOUNDED FINITE VALIDATION, not a numbered round.

## Question and public research reconciliation
Could a prospective Bitcoin post-quantum migration readiness assessment become falsely positive when several observations share one failure domain? This supplements [G1 shared dependencies and robust uncertainty](../../C1-PQL-G1-ROADMAP.md), [G1 dependence bounds](../dependence-bounds-20261210/README.md), and [S1 recovery/authoritative-state ambiguity](../../c1-pql-s1/round-04/README.md). Those earlier results address path availability under dependence and authoritative history loss. This checkpoint addresses a distinct bounded inference problem: grouping multiple observations of a common state under a domain-level fault bound. It is an elementary set argument and finite counterexample, not a claim of mathematical novelty or an actual Bitcoin risk assessment. No new public research series, round count, protocol, consensus rule, currency, primitive or deployment.

## Candidate and conditional result
Let U be a finite universe of possible values of one precisely scoped readiness quantity. In this experiment U={0,1,2}; these values are abstract, not observed Bitcoin adoption fractions, node counts, or actual migration thresholds. Registered reporting domains j=1..n each supply a finite collection of subsets of U. For a sound domain every report contains the actual x; a faulty domain may exclude x. Assume at most f domains are faulty, with 0<=f<n. The domains, their grouping, time/context alignment, completeness and fault bound are stipulated premises, not established by the algorithm. No probabilistic independence is assumed. The universe itself must contain x. Define D_j as the intersection of reports within domain j (empty intersection of a collection of reports is U). A noninformative report is U. Define P_f={x in U: at most f of the D_j exclude x}.

Proof: the actual x belongs to every sound D_j, so x belongs to P_f. Equivalently P_f is the union, over all subsets of n-f domains, of intersections of their D_j. Each member of such an intersection is supported by at least n-f domains; conversely choose n-f among the domains containing a member of P_f. Repeating an identical report within its domain leaves D_j unchanged by idempotence of intersection, so P_f is invariant. This does not imply robustness to added distinct reports or incorrect domain grouping. If P_f is empty the premises/reports are inconsistent. For the toy proposition x>=1, a nonempty P_f wholly above or at 1 supports the proposition, a nonempty P_f wholly below 1 refutes it; otherwise it is indeterminate. Never treat an empty feasible set as support. Any supported proposition holds for the actual x only under the premises. This is a conservative evidence decision, not authorization to migrate, sign, spend or activate a consensus change.

## Executed finite experiment
Three reporting domains, five ordered nonempty integer intervals (three in one domain and one each in the other two), all six intervals in U allowed. Test f=0 and f=1. The candidate counts excluding domains after intersection; the reference independently enumerates subsets of presumed sound domains and intersects all their rows. Common authorship and assumptions, not independent scientific replication. Separately compare each of 216 three-report combinations with triple repetition of the first report per fault budget. No actual signatures, keys, node, network, wallet, live assets, or target. Python 3.13.5 standard library, no randomness. The exact [check.py](check.py) ran twice in the current research tool container, with actual byte-identical [result.json](result.json). Commands from this directory:

```sh
python -I check.py > replay.json
cmp result.json replay.json
sha256sum check.py result.json replay.json
```

Actual initial and replay commands used the same interpreter, exit 0; source and result SHA-256:
- check.py: 651d43407fa3694232a7a135921849fef9e9cf0eff09e4a277034eeff73039b9
- result.json and replay.json: dfae233f967982a95b8e5120cf9da6c3c9ca9c244e9b39f378e4fb0ccd3c2fad

The duplicate replay file is omitted. Exact byte equality requires the recorded interpreter version; otherwise compare semantic fields separately from runtime metadata.

| Assumed faulty domains | Ordered cases | Oracle mismatches | Duplication checks | Duplication mismatches |
|---|---:|---:|---:|---:|
| 0 | 7776 | 0 | 216 | 0 |
| 1 | 7776 | 0 | 216 | 0 |

All 15,552 feasible-set comparisons and 432 duplication comparisons passed. Outcome counts in JSON are enumerations, not measured probabilities. Targeted counterexample: actual synthetic x=0, one faulty domain repeats {2} three times, a sound domain reports {0}, and another sound domain reports U. Under f=1, grouped inference gives P={0,2}, INDETERMINATE; treating each report as a distinct domain under the same numerical fault budget gives {2}, SUPPORTED, excluding the actual value. The latter violates its own row-level fault assumption, illustrating why a domain-level guarantee cannot be replaced with a report-level one.

## Application and limitations
A migration review may use this principle to avoid counting repeated outputs from a shared implementation, data origin or administrative root as additional independent assurance. Actual domain assignment, trustworthy scope, coherent snapshots, uncertainty calibration, omitted observations, and proof that a fault bound applies remain mandatory unresolved obligations. A common-mode error can violate every stipulated bound. The result says nothing about cryptographic security bits, attack probabilities, real migration readiness, Bitcoin consensus, or protocol compatibility. No observed external effect, independent replication, peer review or deployment. Route to G1-06/09/20/25 and S1-04/19–20 as appropriate after actual predecessor reconciliation. Compare formal prior art in robust set-membership estimation and fault-tolerant distributed inference before novelty claims. Preserve the existing publication and release rules, no new license/rights grant. Public negative findings and corrections welcome through the existing review channel.
