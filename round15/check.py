"""Finite synthetic output-policy semantics and reference-state checks; not Bitcoin code."""
from itertools import product
import hashlib, json, sys

# Four abstract credential slots, two epochs. Each clause is (mask, earliest epoch).
CLAUSES = ((5,0),(10,0),(9,0),(6,0),(1,1),(4,1),(3,1),(12,1))
STATES = tuple(product(range(2), range(16)))
POLICIES = [tuple(c for i,c in enumerate(CLAUSES) if p >> i & 1) for p in range(256)]

def accepts(policy, epoch, available):
    return any(epoch >= t and available & mask == mask for mask,t in policy)

def normal(policy):
    # Minimal permitted credential sets in each epoch; include empty rows.
    rows = []
    for epoch in range(2):
        active = {m for m,t in policy if t <= epoch}
        rows.append(tuple(sorted(m for m in active if not any(n != m and n & m == n for n in active))))
    return tuple(rows)

def encoded(rows):
    return b'POLICY-TOY\x01' + b''.join(bytes([len(row), *row]) for row in rows)

def run():
    truth = [frozenset(s for s in STATES if accepts(p,*s)) for p in POLICIES]
    canonical = [encoded(normal(p)) for p in POLICIES]
    evaluations = comparisons = equivalent = 0
    for p,expected in zip(POLICIES,truth):
        for epoch,available in STATES:
            actual = any(available & m == m for m in normal(p)[epoch])
            assert actual == ((epoch,available) in expected)
            evaluations += 1
    for i,j in product(range(256),repeat=2):
        same = truth[i] == truth[j]
        assert (canonical[i] == canonical[j]) == same
        comparisons += 1
        equivalent += same
    # Reference-state model: trusted current view, exact policy encoding and active coin.
    # Digest is an integrity identifier only; no collision-resistance test or proof.
    normal_only = ((5,0),(10,0))
    with_recovery = normal_only + ((1,1),)
    policy_bytes = [encoded(normal(p)) for p in (normal_only,with_recovery)]
    digests = [hashlib.sha256(b).hexdigest() for b in policy_bytes]
    assert digests[0] != digests[1]
    assert all(accepts(normal_only,0,s) == accepts(with_recovery,0,s) for s in range(16))
    assert truth[0] == frozenset()
    # Separate supplied view identity, claimed outpoint/amount/policy, coin status,
    # and reference epoch. Fixed reference coin x/value 10/policy 0.
    cases = accepted = stale_rejected = spent_rejected = wrong_policy_rejected = 0
    for view,point,amount,policy,unspent,epoch,available in product(range(2),range(2),(10,11),range(2),range(2),range(2),range(16)):
        context = view == 1 and point == 0 and amount == 10 and unspent == 1
        policy_ok = policy_bytes[policy] == policy_bytes[0]
        actual = context and policy_ok and accepts(normal_only,epoch,available)
        # Independent direct specification for the fixed reference policy.
        expected = (view,point,amount,policy,unspent)==(1,0,10,0,1) and (available & 5 == 5 or available & 10 == 10)
        assert actual == expected
        cases += 1
        accepted += actual
        stale_rejected += view == 0 and not actual
        spent_rejected += unspent == 0 and not actual
        wrong_policy_rejected += policy == 1 and not actual
    return dict(python=sys.version.split()[0],scope='finite synthetic policy semantics and trusted reference state; no Bitcoin execution',policies=len(POLICIES),semantic_classes=len(set(canonical)),policy_state_checks=evaluations,ordered_policy_pair_checks=comparisons,equivalent_ordered_pairs=equivalent,reference_cases=cases,reference_accepted=accepted,stale_cases_rejected=stale_rejected,spent_cases_rejected=spent_rejected,wrong_policy_cases_rejected=wrong_policy_rejected,mismatches=0)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
