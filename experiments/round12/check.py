"""Finite symbolic binding model. No real cryptography or Bitcoin execution."""
from itertools import product, combinations
import json, sys

X = tuple(range(4))
PAIRS = tuple(combinations(X, 2))
MAPS = tuple(product(X, repeat=4))
BINARY = tuple(product(range(2), repeat=4))

def collisions(f):
    return frozenset((i,j) for i,j in PAIRS if f[i] == f[j])

def compose(f,g):
    return tuple(f[g[x]] for x in X)

def run():
    cases = joint = common_injective = impossible_repaired = 0
    for g in MAPS:
        cg = collisions(g)
        common_injective += not cg
        for a,b in product(BINARY, repeat=2):
            fa,fb = compose(a,g),compose(b,g)
            observed = len(set(zip(fa,fb))) == len(X)
            # Pairwise relational oracle, independent of tuple cardinality.
            expected = not (collisions(fa) & collisions(fb))
            assert observed == expected
            assert cg <= collisions(fa) & collisions(fb)
            assert not (cg and observed)
            joint += observed
            impossible_repaired += bool(cg and observed)
            cases += 1
    independent_cases = independent_joint = independent_either = 0
    for a,b in product(MAPS, repeat=2):
        c1,c2 = collisions(a),collisions(b)
        joint_ok = len(set(zip(a,b))) == len(X)
        either_ok = len(set(a)) == len(X) and len(set(b)) == len(X)
        assert joint_ok == (not (c1 & c2))
        assert either_ok == (not (c1 | c2))
        independent_joint += joint_ok
        independent_either += either_ok
        independent_cases += 1
    return dict(python=sys.version.split()[0],scope='finite exact-intent symbolic maps, not cryptographic security',intents=len(X),common_maps=len(MAPS),injective_common_maps=common_injective,shared_factor_cases=cases,shared_factor_joint_complete=joint,noninjective_common_factor_repaired=impossible_repaired,independent_map_pairs=independent_cases,independent_joint_complete=independent_joint,independent_either_complete=independent_either,mismatches=0)

if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
