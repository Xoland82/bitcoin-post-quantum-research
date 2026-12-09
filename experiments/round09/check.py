"""Synthetic assurance-obligation model; no cryptographic operations."""
from itertools import combinations, product
import json, sys
D = ('ECC', 'SHA2', 'LATTICE', 'SHAKE', 'STATE', 'PARAM', 'BIND', 'VERIFY')
C = {
    'ecc': {'ECC'},
    'ecc_sha2': {'ECC','SHA2'},
    'sf': {'SHA2','STATE'},
    'sl': {'SHA2','PARAM'},
    'ml': {'LATTICE','SHAKE'},
    'sha2_sl': {'SHA2'},
    'shake_sl': {'SHAKE'},
}
COMMON = {'BIND','VERIFY'}
# OR of paths; each path is an AND of checks. Components are abstract obligations.
P = {
    'ecc': [('ecc',)],
    'shrincs': [('sf',), ('sl',)],
    'shrincs_and_ecc': [('sf','ecc'), ('sl','ecc')],
    'shrincs_and_ecc_sha2': [('sf','ecc_sha2'), ('sl','ecc_sha2')],
    'ecc_sha2': [('ecc_sha2',)],
    'shrincs_and_ecc_or_ecc': [('sf','ecc'), ('sl','ecc'), ('ecc',)],
    'shrincs_or_ecc': [('sf',), ('sl',), ('ecc',)],
    'shrincs_and_ml': [('sf','ml'), ('sl','ml')],
    'sha2_sl_and_ml': [('sha2_sl','ml')],
    'shake_sl_and_ml': [('shake_sl','ml')],
}

def subsets(xs):
    return [frozenset(c) for n in range(len(xs)+1) for c in combinations(xs,n)]

def minimize(sets):
    return {s for s in sets if not any(t < s for t in sets)}

def direct(paths, failed):
    # True = at least one path no longer has a surviving check guarantee,
    # or the common enforcement assumption is not established.
    return bool(COMMON & failed) or any(all(C[c] & failed for c in path) for path in paths)

def algebra(paths):
    # Distribute AND-of-ORs for each path into minimal loss sets.
    sets = {frozenset([x]) for x in COMMON}
    for path in paths:
        sets |= {frozenset(x) for x in product(*(sorted(C[c]) for c in path))}
    return minimize(sets)

def names(xs):
    return sorted([sorted(x) for x in xs], key=lambda x:(len(x),x))

def run():
    masks=subsets(D)
    results={}
    for name, paths in P.items():
        truth={f for f in masks if direct(paths,f)}
        cuts=algebra(paths)
        assert minimize(truth)==cuts, name
        for f in masks:
            assert (f in truth)==any(c<=f for c in cuts), (name,f)
        # Also report conditional primitive-only cut sets with shared gates intact.
        results[name]={'minimal_loss_sets':names(cuts),'conditional_sets':names({c for c in cuts if not c & COMMON}),'loss_masks':len(truth)}
    assert results['shrincs_and_ecc_or_ecc']==results['ecc']
    assert ['SHAKE'] in results['shake_sl_and_ml']['conditional_sets']
    assert not any(len(c)==1 for c in results['sha2_sl_and_ml']['conditional_sets'])
    assert ['SHA2'] in results['shrincs']['conditional_sets']
    assert ['SHA2'] in results['shrincs_and_ecc_sha2']['conditional_sets']
    return {'python':sys.version.split()[0], 'scope':'synthetic loss-of-assurance, not proof of forgery or safety; no availability model', 'domains':list(D),'policies':len(P),'failure_subsets':len(masks),'comparisons':len(P)*len(masks),'mismatches':0,'results':results}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
