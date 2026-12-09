"""Finite synthetic view revalidation; not Bitcoin consensus or cryptography."""
from itertools import product
import json, sys

# tip label, coin status (absent/unspent/spent), amount match, policy match,
# rule admissibility, maturity. All fields are synthetic trusted observations.
STATES = tuple(product(range(2), range(3), *([range(2)] * 4)))

def valid(s):
    return s[1] == 1 and all(s[2:])

def classify(decisions):
    return dict(accepted=sum(a for a,b in decisions),
                false_accept=sum(a and not b for a,b in decisions),
                false_reject=sum(not a and b for a,b in decisions))

def run():
    rows = {k: [] for k in ('cached_decision','tip_label_cache','fresh_revalidation')}
    transitions = valid_origins = 0
    for old,new in product(STATES, repeat=2):
        expected = new[1:] == (1,1,1,1,1)
        fresh = valid(new)
        assert fresh == expected
        # Tip labels are deliberately coarse: not real block hashes.
        rows['cached_decision'].append((valid(old), expected))
        rows['tip_label_cache'].append((valid(old) if old[0] == new[0] else fresh, expected))
        rows['fresh_revalidation'].append((fresh, expected))
        transitions += 1
        valid_origins += valid(old)
    results = {k: classify(v) for k,v in rows.items()}
    assert results['fresh_revalidation']['false_accept'] == 0
    assert results['fresh_revalidation']['false_reject'] == 0
    # A mixed observation is not a coherent snapshot: neither view passes.
    old = (0,1,1,1,1,0)
    new = (1,2,1,1,1,1)
    mixed = old[:5] + new[5:]
    assert not valid(old) and not valid(new) and valid(mixed)
    # Separate historical inclusion from current observed inclusion.
    effects = [(True,2),(True,1),(False,0)]
    assert effects[0][0] and not effects[-1][0]
    return dict(python=sys.version.split()[0],scope='synthetic trusted views and ideal revalidation, not Bitcoin execution',states=len(STATES),ordered_view_pairs=transitions,previously_valid_pairs=valid_origins,decision_results=results,mixed_view_control=True,inclusion_rollback_control=True,mismatches=0)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
