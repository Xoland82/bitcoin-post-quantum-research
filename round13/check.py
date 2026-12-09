"""Finite authorization-history closure model. No real cryptography or Bitcoin execution."""
from itertools import product
import json, sys
X = tuple(range(4))
SETS = tuple(frozenset(i for i in X if m >> i & 1) for m in range(16))
MAPS = tuple(product(range(2), repeat=4))

def closure(f, a):
    return frozenset(y for y in X if f[y] in {f[x] for x in a})

def mask(a):
    return sum(1 << x for x in a)

def run():
    cases = checks = injective_pairs = joint_complete_cases = 0
    history_failures = all_history_cases = 0
    for f, g in product(MAPS, repeat=2):
        injective = len(set(zip(f,g))) == len(X)
        injective_pairs += injective
        for a in SETS:
            ca, cb = closure(f,a), closure(g,a)
            observed = ca & cb
            # Compare image/preimage construction with direct existential witnesses.
            for maps, accepted in (((f,),ca),((g,),cb),((f,g),observed)):
                expected = frozenset(y for y in X if all(any(h[x]==h[y] for x in a) for h in maps))
                assert accepted == expected
                checks += 1
            cases += 1
            joint_complete_cases += observed == a
            history_failures += injective and observed != a
            # Enumerate independent subsets of the authorized history.
            # Worst-case closure is attained when both histories equal a.
            union = set()
            for h1,h2 in product((h for h in SETS if h<=a),repeat=2):
                accepted = closure(f,h1) & closure(g,h2)
                assert accepted <= observed
                union.update(accepted)
                all_history_cases += 1
            assert union == observed
    # Joint injection does not imply history closure; full binding is a control.
    f=(0,0,1,1); g=(0,1,0,1); a=frozenset((0,3))
    assert len(set(zip(f,g)))==4 and closure(f,a)&closure(g,a)==set(X)
    assert all(closure(X,a)==a for a in SETS)
    return dict(python=sys.version.split()[0],scope='finite symbolic authorization-history closure; no real cryptography',intents=4,binary_maps=len(MAPS),ordered_map_pairs=len(MAPS)**2,authorized_set_cases=cases,survivor_comparisons=checks,independent_history_subset_cases=all_history_cases,jointly_injective_map_pairs=injective_pairs,joint_exact_history_cases=joint_complete_cases,jointly_injective_but_history_incomplete_cases=history_failures,mismatches=0)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
