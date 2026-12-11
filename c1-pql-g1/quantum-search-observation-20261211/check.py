import json
import platform
from fractions import Fraction as F

N = 8
STEPS = 5

def probabilities(marked):
    # Store amplitudes scaled by sqrt(N); all arithmetic is exact rational.
    a = [F(1)] * N
    out = []
    for _ in range(STEPS):
        assert sum(x*x for x in a) == N
        out.append(sum((a[i]**2 for i in marked), F(0))/N)
        b = [-x if i in marked else x for i,x in enumerate(a)]
        mean = sum(b)/N
        a = [2*mean-x for x in b]
    return out

def reference(m):
    # Independent formulation in the two-dimensional symmetry subspace.
    x = y = F(1)
    out = []
    for _ in range(STEPS):
        out.append(m*x*x/N)
        x,y = (1-F(2*m,N))*x+F(2*(N-m),N)*y, -F(2*m,N)*x+(1-F(2*m,N))*y
    return out

def main():
    cases = mismatches = 0
    for mask in range(1<<N):
        marked = {i for i in range(N) if mask>>i&1}
        p = probabilities(marked)
        expected = reference(len(marked))
        cases += len(p)
        mismatches += sum(x!=y for x,y in zip(p,expected))
    table = {str(m):[str(p) for p in reference(m)] for m in range(N+1)}
    # State 7 alone satisfies all three abstract migration obligations.
    # Feasible worlds are arbitrary stipulated subsets, not real chain state.
    false_support = unsafe_worlds = empty = supported = 0
    for mask in range(1<<N):
        worlds = {i for i in range(N) if mask>>i&1}
        bad = worlds-{7}
        if not worlds:
            empty += 1
        elif not bad:
            supported += 1
        else:
            unsafe_worlds += 1
            # A single ideal measurement can fail to find a counterexample.
            if probabilities(bad)[2] < 1:
                false_support += 1
    assert mismatches == 0 and supported == 1 and empty == 1
    assert probabilities({0,1})[1] == 1 and probabilities({0,1})[2] == F(1,4)
    print(json.dumps({'schema':'g1-quantum-search-observation-v1','python':platform.python_version(),
        'states':N,'iterations':list(range(STEPS)),'exact_probability_comparisons':cases,
        'mismatches':mismatches,'probabilities_by_marked_count':table,
        'migration_world_sets':256,'empty_world_sets':empty,'supported_world_sets':supported,
        'world_sets_with_counterexample':unsafe_worlds,
        'world_sets_with_nonzero_miss_probability_after_two_iterations':false_support},indent=2,sort_keys=True))

if __name__ == '__main__':
    main()
