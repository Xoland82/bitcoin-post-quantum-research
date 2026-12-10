# G1 supplementary checkpoint — sharp availability bounds with unknown dependence

2026-12-10 | exact baseline 99ac07dee06303ee709e734ea86b43202ae41b0e | analytical derivation and finite checks; no numbered round completion.

## Scope

The [earlier precursor](../precursor-20261210/README.md) compares X=(A AND B) OR (C AND D) with Y=A AND (B OR C), using domain survival events A,B,C,D. It correctly assumes independence for its numerical formulas. Here assume only equal marginals P(A)=P(B)=P(C)=P(D)=p, arbitrary joint distribution, 0<=p<=1. Keep the same domain/path structure; neither statistical independence nor physical rock parameters are assumed. Availability is not unauthorized acceptance, security strength or cryptographic failure probability.

## Sharp bounds (manual derivation)

max(0,2p-1) <= P(X) <= min(1,2p).
max(0,2p-1) <= P(Y) <= p.

Proof: each system contains A intersect B, whose probability is at least max(0,2p-1) by the complement union bound. X is the union of two events each with probability at most p; Y is contained in A. To attain all bounds, let U be uniform on [0,1], E={U<=p}, H={U>1-p}. E and H have probability p, intersection max(0,2p-1), union min(1,2p). For X lower set A=C=E, B=D=H; for upper A=B=E, C=D=H. For Y lower A=E, B=C=H, D=E; for upper A=B=C=D=E. These are separate witness distributions for each extremum. No claim that all intermediate values or extrema are simultaneously attained under one specified dependence. The model uses established elementary probability inequalities, not a novel theorem.

At p=.9, X lies in [.8,1], Y in [.8,.9]. Independence gives .9639 and .891, respectively, as previously computed. At p=.5 a common joint distribution with equal probability on masks 5 and 10 (A,C survive or B,D survive) gives X=0 and Y=.5, reversing the independent-case ordering despite identical marginals. Thus structural cut cardinality alone neither identifies probability nor guarantees a probabilistic ranking when dependence is unknown.

## Executed finite check

Enumerate all 16^4 ordered equally weighted four-scenario models, each mask encodes surviving A/B/C/D bits 1/2/4/8. Keep models with equal marginals. Compare observed counts to exact integer bounds and require all extrema to be attained for p=0,1/4,1/2,3/4,1. Counts include permutations of equivalent distributions; no statistical sample or estimated real frequencies. The exact function in [experiment.js](experiment.js) was executed in the isolated ECMAScript tool, runtime version not exposed. Offline replay: `node experiment.js`; Node CLI not executed here. [Observed result](result.json) contains extrema and witnesses.

- 65536 ordered models enumerated, 1810 satisfying equal marginals.
- 3640 bound/extremum checks, 0 violations.
- Same-distribution ranking reversal verified. Manual derivation covers all real p; finite test only covers the five specified marginal levels. Common authorship, no independent replication.

## Prior art / source limits

Historical NASA NPR 8621.1 Appendix I-3.5, https://nodis3.gsfc.nasa.gov/displayCA.cfm?Internal_ID=N_PR_8621_0001_&page_name=AppdxI35 (full HTML observed 2026-12-10): Boolean fault-tree and minimal cut set method; explicitly cancelled 2004, not current normative requirements. Established engineering precedent, not a validation of Bitcoin models. TU Delft risk/reliability teaching material https://tudelft-citg.github.io/MUDE/reliability-system/overview.html and Ferson et al. probability-bounds literature https://www.sciencedirect.com/science/article/pii/S0951832004000560 are relevant discovery leads (search excerpts, not full-text validation in this run). Existing G1 geology sources remain separate; this study does not validate field geology. Route result into G1-09, G1-20 and G1-25; use explicit joint uncertainty and distinguish cut cardinality from probability before optimizing. No new series, duplicate round, live assets, real cryptographic operation, legal grant or private material.
