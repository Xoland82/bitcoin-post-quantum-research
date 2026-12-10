# G1 supplementary checkpoint — sharp heterogeneous marginal bounds and robust ranking

2026-12-10 | Baseline `f2a50bdd2d96dd0e16453f63bf488ec06b944366` | G1-09/11/20/21/25/26/29; supplementary checkpoint only, no completed numbered round.

## Scope and theorem

On one common probability space let X=(A AND B) OR (C AND D), Y=A AND (B OR C), with arbitrary dependence and marginal probabilities a,b,c,d in [0,1]. Write l=max(0,a+c-1), u=min(a,c), r=max(0,c+d-1). The six sharp endpoints are:

- L_X=max(0,a+b-1,c+d-1); U_X=min(1,min(a,b)+min(c,d)).
- L_Y=max(0,a+max(b,c)-1); U_Y=min(a,b+c).
- L_Delta=max(r-u,b-1); U_Delta=min(d,c-l,b+d-l), for Delta=P(X)-P(Y).

Each endpoint is separately attainable for every real marginal tuple on a nonatomic probability space. No claim that distinct endpoints are simultaneously attained. Convex mixing of admissible distributions gives the intervening values.

### Manual proof: individual ranges

For X, AB and CD intersections have the usual two-event Fréchet bounds. Minimize each intersection and nest the two intersections to minimize their union; maximize each intersection and give them the least possible overlap to maximize their union. For any chosen pair intersection of admissible size, the remaining parts of the two events fit in its complement: the sum of those remaining sizes does not exceed the complement by the lower Fréchet bound. The two pairs can be constructed separately on the same unit interval once the intersections are fixed. For Y, the smallest B union C has size max(b,c) (nested events); the largest has size min(1,b+c). Choose the least or greatest feasible overlap with A respectively. D is unconstrained by Y.

### Manual proof: joint ranking

The positive exclusive event is E=C AND D AND NOT A. The negative exclusive event is F=A AND C AND NOT B AND NOT D. Delta=P(E)-P(F); also pointwise X-Y=CD-AC+ABC(1-D).

Lower bound: Delta>=P(CD)-P(AC)>=r-u; also Delta>=-(1-b), since F is a subset of NOT B. For attainability choose P(AC)=u. Place D first outside C (capacity 1-c), then inside AC, then in C outside A. Thus the amount of D in C is r, its part in AC is min(r,u), and P(E)=max(0,r-u). Place B outside AC minus D as far as possible, giving P(F)=min(max(0,u-r),1-b). Subtracting attains max(r-u,b-1).

Upper bound: write t=P(AC)>=l and e=P(E). Then e<=min(d,c-t). Within AC, B and the remaining D cover at most b+d-e; hence P(F)>=max(0,t-b-d+e). Therefore Delta<=min(e,b+d-t)<=min(d,c-l,b+d-l). For attainability choose t=l and e=min(d,c-l). Place remaining D first in AC (up to t), then outside C; feasible since e+t is at least c+d-1 if the leftover requires this capacity (equivalently d-e-t<=1-c). Place B first in AC minus D, then anywhere in the remaining space. This realizes P(F)=max(0,l-b-(d-e)) and attains the upper bound. These constructions need no independence premise.

The equal-marginal result in the [earlier checkpoint](../dependence-lab-20261210/README.md) follows on setting a=b=c=d. This is a scoped mathematical derivation based on elementary probability, not a claim of novelty.

## Executed finite laboratory

Enumerate the complete set of 16-state histograms with denominators 4,6,8, now checking all marginal tuples rather than restricting to equal marginals. Compare all six formula endpoints to the exact observed extrema for every tuple. Check every histogram against the three bounds and check count identities. A deliberately false universal ranking is refuted by observed negative differences. Histograms overlap the earlier laboratory and are not claimed as new unique distributions.

| n | histograms | marginal tuples | integer checks | violations |
|---:|---:|---:|---:|---:|
| 4 | 3876 | 625 | 16006 | 0 |
| 6 | 54264 | 2401 | 179602 | 0 |
| 8 | 490314 | 6561 | 1516872 | 0 |

Exact integer implementation: [experiment.js](experiment.js). Actual output: [result.json](result.json). The archived function was executed in the isolated ECMAScript tool, runtime version not exposed; Node CLI not executed here. Offline replay: `node experiment.js`. Finite verification complements, but does not replace, the manual proof or independent review.

## Research narrowing and limitations

If L_Delta>=0, X is never worse under the specified marginals; if U_Delta<=0, Y is never worse; if L_Delta<0<U_Delta, both strict rankings are possible. Equal endpoints zero imply equality throughout. Counts of grid tuples are not probabilities of real architectures. Use this exact analytical oracle instead of redundant enumeration in dependent G1 work, keeping small regression fixtures. For marginal intervals or pair constraints, constrain the existing finite probability polytope; do not assume empirical independence.

Public [S1 roadmap](../../C1-PQL-S1-ROADMAP.md) and [research principles](../../RESEARCH-PRINCIPLES.md) require separate authorization, state freshness, evidence, and effect obligations. Availability is not authorization safety, and no probabilistic availability result can compensate for an unmet mandatory safety proof. Keep these axes distinct. This checkpoint does not close S1 or G1 prerequisites, prove Bitcoin consensus compatibility, infer real probabilities, verify physical geology, or change any deployed protocol. No real assets, keys, transactions, practical attacks or private data. No licensing expansion or formal release.
