"""Synthetic Bitcoin authorization policy feasibility; no cryptographic operations."""
from itertools import combinations
import json, sys

def subsets(items):
    return [frozenset(c) for k in range(len(items)+1) for c in combinations(items,k)]

def check(domains):
    keys=tuple(domains)
    paths=subsets(keys)[1:]
    failures=('SHA2','SHAKE','LATTICE')
    available=[frozenset(keys)-{k} for k in keys]
    safe_paths={p for p in paths if all(any(f not in domains[k] for k in p) for f in failures)}
    # Policy is an OR of nonempty AND paths. Enumerate every nonempty path family.
    count=0; feasible=0; mismatch=0; min_paths=None; witnesses=[]
    oracle=all(any(p<=a for p in safe_paths) for a in available)
    for mask in range(1,1<<len(paths)):
        policy=[p for i,p in enumerate(paths) if mask>>i&1]
        safe=all(p in safe_paths for p in policy)
        live=all(any(p<=a for p in policy) for a in available)
        # Independent valuation: evaluate the monotone Boolean authorization function
        # at every modeled compromised-check set and every available-check set.
        accepts=lambda s:any(p<=s for p in policy)
        secure2=all(not accepts({k for k in keys if f in domains[k]}) for f in failures)
        live2=all(accepts(a) for a in available)
        assert (safe,live)==(secure2,live2)
        count+=1
        if safe and live:
            feasible+=1
            n=len(policy)
            if min_paths is None or n<min_paths:
                min_paths=n; witnesses=[]
            if n==min_paths: witnesses.append(sorted(''.join(sorted(p)) for p in policy))
    assert bool(feasible)==oracle
    return dict(keys=list(keys),policy_families=count,safe_paths=len(safe_paths),feasible=feasible,min_paths=min_paths,minimal_path_count_witnesses=sorted(witnesses),mismatches=mismatch)

A={'LATTICE','SHAKE'}; B={'SHA2'}; C={'SHAKE'}
results={name:check(d) for name,d in {
    'two_keys':{'A':A,'B':B},
    'three_keys_shared_SHAKE':{'A':A,'B':B,'C':C},
    'four_keys_two_per_family':{'A':A,'B':B,'C':A,'D':B},
}.items()}
assert results['two_keys']['feasible']==0
assert results['three_keys_shared_SHAKE']['feasible']==0
assert results['four_keys_two_per_family']['feasible']>0
print(json.dumps(dict(python=sys.version.split()[0],scope='ideal monotone policy, separate single assumption loss and single signer outage, common enforcement intact; no real Bitcoin or cryptography',results=results,total_policy_families=sum(r['policy_families'] for r in results.values()),mismatches=0),indent=2))
