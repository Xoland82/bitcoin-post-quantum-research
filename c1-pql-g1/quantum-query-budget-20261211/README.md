# G1 supplementary checkpoint — minimax ideal-query budgets for migration counterexample search
2026-12-11 | Public exploratory research | acquisition baseline `dd4f287ea8507fe11971701a6c3e1339ba38ed21` | BOUNDED CLASSICAL SIMULATION, not a numbered round.

## Question
Extend [the quantum-search observation checkpoint](../quantum-search-observation-20261211/README.md) with a resource-matched question: among a restricted class of fixed schedules of independently reset ideal Grover shots, which minimizes the worst-case probability of missing a counterexample when the nonzero marked count is unknown? Reuse prior amplitude-amplification references (Grover, Boyer et al., Brassard et al.); no new quantum algorithm, full prior-art audit, or novelty claim. The states are abstract migration-readiness labels, not actual Bitcoin data. No keys, transactions, cryptanalysis, live systems or quantum hardware.

## Model and exact optimization
For N=8,16,32, unknown marked count m in {1,...,N-1}, use exact rational scaled state amplitudes to compute the ideal success probability p(m,k) for k=0,...,4 Grover iterations. Each independent shot costs k+1 abstract oracle calls, including one classical candidate verification even for a failed shot. Choose nonnegative integer counts c_k subject to sum((k+1)c_k)=B, for B=1,...,12. Minimize max_m product_k (1-p(m,k))^c_k. Fixed nonadaptive schedules, independent ideal resets, perfect oracle and measurement, no noise or state-preparation/reflection costs. The number of shots is not the number of oracle calls. An early stop upon verified hit could save actual calls, but the fixed allocation is the reported budget. Compare against uniform classical sampling without replacement with min(B,N) queries, whose worst-case miss for m>=1 is max(N-B,0)/N (m=1). This is not a comparison against every classical or quantum algorithm; structured constraints may permit much better classical procedures.

## Executed evidence
Python 3.13.5, standard library only. Two exact executions in a classical tool container:
```sh
python -I check.py > replay.json
cmp result.json replay.json
sha256sum check.py result.json replay.json
```
The archived result is the actual initial output; replay byte-identical (exit 0). Source SHA-256 4325dd3327c05dee8f8b01a2e2f052c9f15cbfe5f95fa27668c676ba5d2c26f4; result/replay SHA-256 2d4ad43d341d5b494af8e8c73d127abf35cba1283dcdfeb49a7fe89495e163f2. Exact runtime metadata requires same interpreter version. See [code](check.py) and [results](result.json). Enumerate 196 schedule-budget pairs for each N, 588 across three models, covering 36 N/budget settings. Compare all schedule sets against a separately formulated recursive construction by last shot, compare minimax optima, verify classical combinatorial formula and state normalization. All assertions passed. Reference shares arithmetic and authorship, not independent scientific replication. No random samples or empirical probabilities. At budget 12 each model has 47 schedules.

| N | Best counts for k=0,1,2,3,4 | Worst-case miss (exact) | Classical comparator |
|---:|---|---|---|
| 8 | 5,2,1,0,0 | 1/256 | 0 |
| 16 | 3,3,1,0,0 | 3113912109375/281474976710656 | 1/4 |
| 32 | 3,1,1,1,0 | 2038763729840359921/73786976294838206464 | 5/8 |

At N=8 the full classical check dominates at budgets >=8. At N=16 and 32 the restricted ideal schedules improve the specified comparator for budgets 3–12, but not budgets 1–2. Even the best restricted schedule is not an absence certificate. In the actual explicit finite-world problem, directly inspecting the set may be preferable. No measured wall-clock, energy, hardware or cryptographic advantage. No claim that these schedules optimize over adaptive, randomized, variable-length or general quantum algorithms; the bounded search proves only optimality among enumerated fixed counts. Query unit is an abstract model, not an hour or an actual processor instruction.

## Learning and next validation
Separate exploration from the universal migration determination; candidate hits need independent validation, and no-hit cannot prove absence without justified coverage/error policy. Compare against exact classical constraints and proof checking before considering a reversible oracle or hardware. Reconcile with G1-20/24/25 and S1-19/20; no duplicate numbered-round credit. This is a material scoped positive and negative result, not a real migration assessment, protocol proposal, cryptographic security claim or new rights grant. Independent replication and prior-art review remain open; the existing publication/release rules remain unchanged.
