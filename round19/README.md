# Bitcoin research round 19: conservation-aware migration lineage and cohort accounting

2026-12-09 | Research note 09 | [Research issue #1](https://github.com/Xoland82/bitcoin-post-quantum-research/issues/1)

## Question and scope

Continue round 18 by tracking possible value allocations from a fixed reference cohort through ordinary non-coinbase transactions. A transaction consumes specific prior outputs and creates new outputs; input value equals output value plus fee. Consensus does not assign unique individual satoshi lineage from inputs to outputs. An allocation is an accounting hypothesis, not proof of identity, ownership, wallet intent or an individual coin's path. Do not equate aggregate value conservation with observed cryptographic migration.

Let T be total input value, C the amount attributable to the cohort under a specified accounting model (0<=C<=T), and P the sum of output capacities classified as target-policy outputs (0<=P<=T). Other outputs and fee sink have combined capacity T-P. Let x denote the cohort allocation to the target outputs. Then max(0,C-(T-P))<=x<=min(C,P). Necessity follows from nonnegativity, capacity and conservation. Sufficiency follows because x can be assigned within the target capacities and C-x within the complementary capacities, with integer amounts. The interval is tight under unrestricted divisible integer allocation and known C,T,P; no additional assignment constraints or unique provenance assumed. A fee is an exit from the tracked spendable cohort in this model, not destruction of Bitcoin supply; actual fee recycling via coinbase, burn/exit treatment, reorganization, unknown starting cohort, and additional lineage evidence need separate treatment. The target policy classification itself is assumed, not independently verified.

## Correlation and multi-step accounting

A cohort of four units is mixed with four other units, then split into two outputs of four units each. Each output separately admits an interval [0,4], but the joint cohort allocation must sum to four. Adding independent maxima falsely gives eight. A subsequent transaction spends the first child to an output of capacity three and a fee of one. Enumerating all compatible histories yields target allocation [0,3]; merging both remaining children without another fee yields [3,4]. Fees plus remaining allocated value sum to four in every history. Count each live frontier output once; do not sum ancestors with descendants or add independently optimized upper bounds as if jointly attainable. A general transaction DAG can be represented by one shared set of integer flow variables with capacity and conservation constraints, with min/max of an explicit migration objective over feasible allocations. This is a proposed extension, not implemented or proved for arbitrary DAGs here. Unknown evidence, chain membership and policy security require separate gates.

## Executed finite checks

Python 3.13.5 standard library, assertions enabled. Enumerated total values 1..12, cohort 0..T, target capacity 0..T and fee 0..T-P, with remaining residual capacity T-P-fee. 4,549 capacity/cohort cases, 18,563 feasible integer allocation tuples, 13,647 interval checks (three bins per case) against enumerated extrema and integer contiguity. 2,937 cases have a non-singleton target interval. Eight compatible two-step histories in the split/fee control; merge interval [3,4]. Zero assertion mismatches; two executions produced byte-identical result JSON. Same-author analytical and enumeration checks, not independent review. Counts are synthetic, not empirical frequencies. No real addresses, ownership inference, actual signatures, keys, wallets, live funds, network interaction or Bitcoin runtime. Run python check.py, compare stdout with result.json and verify SHA256SUMS.

## Sources and prior art

Scoped retrieval 2026-12-09:
- https://github.com/bitcoin/bitcoin/blob/f0de87f040621468b956f01f526a43a010310501/src/consensus/tx_verify.cpp (blob e580a9d2947b82500aca6037de75ab2877f42736, Consensus::CheckTxInputs inspected for available inputs, amount range, output sum and fee computation).
- https://developer.bitcoin.org/reference/transactions.html (outpoint and output semantics; explanatory reference).
- https://bitcoin.org/bip/361/ (draft migration/sunset, not adoption).
- https://researchportal.hw.ac.uk/en/publications/context-matters-methods-for-bitcoin-tracking/ (prior research on tracking methods and their limitations; landing-page excerpt).
- https://docs.ordinals.com/overview.html (FIFO satoshi assignment is an explicit convention in ordinal theory, not evidence of a uniquely mandated Bitcoin consensus allocation).
The flow bounds are elementary capacity/conservation reasoning; no novelty or security improvement claim. No full implementation audit, actual chain-state measurement, empirical calibration or independent replication. This model does not assess persons, ownership or illicit activity.

## Review and next gate

Earlier rounds provide research obligations and bounded checks, not a finished PQ construction. A unified candidate, explicit threat model, concrete security reduction, resource comparison and independent review remain open. Next prioritize globally consistent migration-flow bounds across an acyclic synthetic transaction graph, verified frontier/fee accounting and independent solver comparison. The original rounds 01–12 integrity snapshot remains intact; subsequent notes are additive: [13](../round13), [14](../round14), [15](../round15), [16](../round16), [17](../round17), [18](../round18), and this round. No deployment recommendation.
