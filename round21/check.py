"""Ideal four-slot policy comparison. No signatures, keys or Bitcoin execution."""
from itertools import product
import json, sys

# A0,A1 are family A; B0,B1 are family B. Bit masks identify slots only.
POLICIES = {'single_pair': (5,), 'diagonal_pairs': (5,10),
            'all_cross_pairs': (5,9,6,10)}
MASKS = range(16)

def accepts(paths, mask):
    return any(mask & p == p for p in paths)

def oracle(name, mask):
    a0,a1,b0,b1 = (bool(mask & (1<<i)) for i in range(4))
    if name == 'single_pair': return a0 and b0
    if name == 'diagonal_pairs': return (a0 and b0) or (a1 and b1)
    return (a0 or a1) and (b0 or b1)

def run():
    rows = {}
    comparisons = 0
    for name,paths in POLICIES.items():
        for mask in MASKS:
            assert accepts(paths,mask) == oracle(name,mask)
            comparisons += 1
        bad = [m for m in MASKS if accepts(paths,m)]
        minimal = [m for m in bad if not any(n != m and n & m == n for n in bad)]
        assert set(minimal) == set(paths)
        security = recovery = both = 0
        for compromised, unavailable in product(MASKS,repeat=2):
            safe = not accepts(paths,compromised)
            # Honest-only recovery: exclude both compromised and unavailable slots.
            honest = 15 & ~(compromised | unavailable)
            live = accepts(paths,honest)
            assert safe == (not oracle(name,compromised))
            assert live == oracle(name,honest)
            comparisons += 2
            security += safe; recovery += live; both += safe and live
        one_loss = sum(accepts(paths,15 ^ (1<<i)) for i in range(4))
        cross_loss = sum(accepts(paths,15 ^ a ^ b) for a,b in product((1,2),(4,8)))
        assert all(not accepts(paths,m) for m in (3,12))
        assert all(not accepts(paths,15 ^ m) for m in (3,12))
        rows[name] = dict(minimal_compromise_masks=sorted(minimal),safe_cases=security,
                          honest_recovery_cases=recovery,both_cases=both,
                          single_outage_recovered=one_loss,cross_family_two_outages_recovered=cross_loss)
    assert rows['all_cross_pairs']['cross_family_two_outages_recovered'] == 4
    assert rows['diagonal_pairs']['cross_family_two_outages_recovered'] == 2
    assert not accepts(POLICIES['diagonal_pairs'],9)
    assert accepts(POLICIES['all_cross_pairs'],9)
    return dict(python=sys.version.split()[0],scope='ideal fixed-key Boolean policies; no cryptography',
                policies=len(POLICIES),compromise_outage_pairs_per_policy=256,
                predicate_comparisons=comparisons,results=rows,mismatches=0)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
