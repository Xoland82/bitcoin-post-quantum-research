"""Finite symbolic authorization-scope check, not a Bitcoin or signature implementation."""
from itertools import product
import json, sys
FIELDS = ('network_context','spent_output','prevout_data','destination_and_value','policy_key_tuple','rule_epoch','signature_mode')
N = len(FIELDS)
FULL = (1 << N) - 1
intents = list(product((0,1), repeat=N))
base = intents[0]
# An ideal surviving check authenticates only its projection of the authorized intent.
# A non-surviving check places no constraint, by definition of this abstraction.
def projected(intent, mask):
    return tuple(value for i,value in enumerate(intent) if mask & (1<<i))

def run():
    accepted = []
    for mask in range(FULL+1):
        ref = projected(base, mask)
        accepted.append(frozenset(i for i,x in enumerate(intents) if projected(x,mask)==ref))
    comparisons = both_complete = one_survives_complete = 0
    for a,b in product(range(FULL+1), repeat=2):
        for surviving in ((a,), (b,), (a,b)):
            actual = set(range(len(intents)))
            union=0
            for mask in surviving:
                actual.intersection_update(accepted[mask]); union |= mask
            # Independent coordinate-coverage criterion for exact intent, not crypto.
            assert (actual=={0}) == (union==FULL)
            assert len(actual)==2**(N-union.bit_count())
            comparisons += 1
        both_complete += (accepted[a]&accepted[b])=={0}
        one_survives_complete += accepted[a]=={0} and accepted[b]=={0}
    # Complementary scopes can cover intent together but not with either check alone.
    a=1; b=FULL^a
    assert accepted[a]&accepted[b]=={0} and len(accepted[a])>1 and len(accepted[b])>1
    assert accepted[FULL]=={0}
    assert len(accepted[FULL^1])==2
    return dict(python=sys.version.split()[0],scope='ideal symbolic fixed-intent projection, no cryptography, no Bitcoin execution',fields=FIELDS,intents=len(intents),projection_pairs=(FULL+1)**2,comparison_cases=comparisons,both_surviving_complete_pairs=both_complete,either_surviving_complete_pairs=one_survives_complete,mismatches=0)

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
