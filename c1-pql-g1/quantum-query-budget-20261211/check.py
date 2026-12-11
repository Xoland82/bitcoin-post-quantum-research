import json
import platform
from fractions import Fraction as F
from math import comb
from functools import lru_cache

# Independent shots, exact ideal amplitudes; one verification call per shot.
MAX_COST = 12
MAX_K = 4

def probabilities(n, m):
    a = [F(1)] * n
    out = []
    for k in range(MAX_K + 1):
        assert sum(x*x for x in a) == n
        out.append(sum((x*x for x in a[:m]), F(0))/n)
        b = [-x if i < m else x for i,x in enumerate(a)]
        mean = sum(b)/n
        a = [2*mean-x for x in b]
    return out

def schedules(b, j=0):
    if j > MAX_K:
        if b == 0:
            yield ()
        return
    for c in range(b//(j+1)+1):
        for rest in schedules(b-c*(j+1), j+1):
            yield (c,)+rest

def miss(probs, counts):
    p = F(1)
    for x,c in zip(probs, counts):
        p *= (1-x)**c
    return p

def classic(n,b):
    # Worst case m=1 among nonempty marked sets; without replacement.
    return F(max(n-b,0),n)

def main():
    out = {'schema':'g1-ideal-search-budget-v1','python':platform.python_version(),
           'budget_unit':'oracle calls including one candidate verification per shot',
           'max_cost':MAX_COST,'max_iterations_per_shot':MAX_K,'models':{}}
    for n in (8,16,32):
        # Migration model has one universally satisfying label; m cannot equal n.
        probs = [probabilities(n,m) for m in range(1,n)]
        @lru_cache(None)
        def optimize(b):
            best = None
            tested = 0
            for c in schedules(b):
                values = [miss(p,c) for p in probs]
                key = (max(values),c)
                if best is None or key < best:
                    best = key
                tested += 1
            return best,tested
        # Separate reference dynamic enumeration of every ordered shot sequence.
        # Convert it to count tuples and verify the exact candidate schedule set.
        @lru_cache(None)
        def ref_sets(b):
            if b == 0:
                return frozenset({(0,)*(MAX_K+1)})
            s = set()
            for k in range(min(MAX_K,b-1)+1):
                for x in ref_sets(b-k-1):
                    y=list(x);y[k]+=1;s.add(tuple(y))
            return frozenset(s)
        budgets={}
        total=0
        for b in range(1,MAX_COST+1):
            (worst,c),tested=optimize(b)
            ref=ref_sets(b)
            assert set(schedules(b)) == ref and tested == len(ref)
            # Compare minimax value against independently generated schedule set.
            assert worst == min(max(miss(p,x) for p in probs) for x in ref)
            vals=[miss(p,c) for p in probs]
            # Verify classical formula for all nonempty marked counts.
            q=min(b,n)
            classical=max(F(comb(n-m,q),comb(n,q)) for m in range(1,n))
            assert classical == classic(n,b)
            budgets[str(b)]={'schedules':tested,'counts_by_k':list(c),
              'worst_miss':str(worst),
              'worst_marked_counts':[m for m,x in enumerate(vals,1) if x==worst],
              'classical_worst_miss':str(classical),
              'strictly_better_than_classical':worst<classical}
            total+=tested
        out['models'][str(n)]={'schedule_budget_pairs':total,'budgets':budgets}
    print(json.dumps(out,sort_keys=True,separators=(',',':')))

if __name__ == '__main__':
    main()
