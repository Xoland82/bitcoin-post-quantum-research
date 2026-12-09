# Bitcoin research round 20: globally consistent migration flow bounds

2026-12-09 | Research note 10 | [Research index](../RESEARCH-INDEX.md)

## Scope and theorem

Extend round 19 from local allocations to a shared capacitated directed acyclic graph. Ordinary transactions are vertices, outputs are edges, and each live frontier output or fee exit is represented exactly once by a terminal. Fixed source cohort supplies sum to C. Integer capacities and conservation constrain feasible allocations; terminal sets P (selected target) and Q (all other terminals) partition the terminal universe. Assume a complete feasible flow of value C exists; otherwise reject the model as infeasible. No lower-bound edge constraints other than fixed source supply, no extra side constraints, and no uniquely mandated satoshi lineage are assumed.

Let F(S) be the maximum source-to-sink flow when only terminals in S are connected to the sink. Then the exact extrema of the target allocation among full flows are C-F(Q) and F(P). Necessity follows by restricting a complete flow to paths ending in the respective terminal set and by conservation. Sufficiency: compute an integral maximum flow to P, add the missing terminal-to-sink edges and augment to a complete flow. Augmenting paths can be taken simple and stop at the sink, so they cannot reverse the previously attained flow on the selected terminal-to-sink edges. By the max-flow theorem and full feasibility this extends to total C. The selected total cannot exceed F(P), since a complete acyclic flow decomposes into source-terminal paths and retaining only selected paths gives a feasible flow to P. The same argument for Q proves the minimum. Source arcs sum to C, so all are saturated in a full flow. This is a standard network-flow application, not a novel cryptographic result.

A fee sink is an exit from the modeled tracked spendable cohort, not destruction of Bitcoin supply. The graph and target classifications are assumed correct, coherent and complete. Real fee recycling, coinbase, burn/exit accounting, reorganization, cohort membership, target security, and actual consensus need separate verification. No inference about individuals, ownership, wallet intent or illicit activity.

## Executed finite checks

Python 3.13.5 standard library, assertions enabled. One fixed synthetic split/branch/remerge topology with two source supplies, three fee terminals and two final output terminals. Enumerated initial total 1..4, external value 0..2, all admitted cohort allocations, capacities and fees for this topology. 19,781 graph configurations; 64,634 compatible allocation histories. Confirmed full supply feasibility in every graph. Compared augmenting-path maximum flow bounds with full enumeration for three terminal objectives per graph (target, all fees, all remaining outputs): 59,343 interval comparisons, zero assertion mismatches. Target interval non-singleton in 9,395 cases. A bottleneck fixture with cohort four, target capacity four, forced fee exit two and external noncohort value two yields exact target interval [2,2], while a naive aggregate upper bound is four. Two executions produced byte-identical result JSON. Same-author algorithms sharing the model, not independent review or validation of a real graph. Counts are enumeration counts, not probabilities. Run python check.py, compare stdout with result.json and verify SHA256SUMS.

## Primary sources and limitations

Scoped web search excerpts, 2026-12-09:
- https://courses.csail.mit.edu/6.854/21/Notes/n07-flow_computation.html (augmenting paths and integer capacities).
- https://courses.csail.mit.edu/6.854/21/Scribe/s6-maxflow/s6-maxflow.html (max-flow min-cut theorem).
- https://www.cs.cornell.edu/~rafael/networks-html/chapter6.html (integral flow reasoning).
- https://developer.bitcoin.org/reference/transactions.html (outpoint reference semantics; explanatory source).
- Earlier pinned Bitcoin Core source and lineage review in round19, not newly audited here.

No full literature review, machine-checked general theorem, arbitrary topology test, independent solver review, real Bitcoin execution or actual ledger acquisition. No real addresses, signatures, keys, wallets, funds or network interactions in the experiment. No claim of Bitcoin security improvement or new primitive. The next priority is consolidation into a concrete future-output candidate and threat model, not indefinite accumulation of toy-model rounds. See the multidisciplinary research agenda.
