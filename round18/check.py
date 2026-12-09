"""Synthetic cohort coverage and conditional event bounds; no Bitcoin execution."""
from itertools import product
import json, sys

WEIGHTS = (1, 2, 4, 8)
# M: evidenced migrated at reference view; R: evidenced residual; U: unknown.
# Status evidence and fixed cohort membership are assumed sound in this model.
def bounds(status, weights):
    total = sum(weights)
    lower = sum(w for s,w in zip(status,weights) if s == 'M')
    upper = total - sum(w for s,w in zip(status,weights) if s == 'R')
    return lower, upper

def run():
    patterns = completions = checks = 0
    gate_accept = unsafe_gate_accept = 0
    for status in product('MRU', repeat=4):
        possible = list(product(*( ('M','R') if s == 'U' else (s,) for s in status)))
        for weights in ((1,1,1,1), WEIGHTS):
            lo,hi = bounds(status,weights)
            observed = [sum(w for s,w in zip(p,weights) if s == 'M') for p in possible]
            assert (lo,hi) == (min(observed),max(observed))
            checks += 1
        patterns += 1
        completions += len(possible)
        # Conservative illustrative gate: complete coverage AND all other gates.
        for finality,recovery,authority in product((False,True),repeat=3):
            gate = bounds(status,WEIGHTS)[0] == sum(WEIGHTS) and finality and recovery and authority
            expected = all(all(s == 'M' for s in p) for p in possible) and finality and recovery and authority
            assert gate == expected
            gate_accept += gate
            unsafe_gate_accept += gate and not expected
    # Three loss events over four equiprobable synthetic worlds.
    # Counts of worlds are exact probabilities with denominator four.
    sets = [frozenset(i for i in range(4) if mask >> i & 1) for mask in range(16)]
    event_cases = strict = equal = 0
    for events in product(sets,repeat=3):
        actual = len(set().union(*events))
        upper = min(4,sum(map(len,events)))
        assert max(map(len,events)) <= actual <= upper
        event_cases += 1
        strict += actual < upper
        equal += actual == upper
    shared = ({0},{0},{0})
    disjoint = ({0},{1},{2})
    assert [len(set().union(*e)) for e in (shared,disjoint)] == [1,3]
    return dict(python=sys.version.split()[0],scope='synthetic fixed cohort and equiprobable worlds; no Bitcoin risk estimates',cohort_patterns=patterns,compatible_completion_cases=completions,coverage_bound_checks=checks,retirement_gate_cases=patterns*8,retirement_gate_accept=gate_accept,retirement_gate_false_accept=unsafe_gate_accept,event_triples=event_cases,union_bound_strict=strict,union_bound_equal=equal,example=dict(weights=list(WEIGHTS),status=['M','M','M','U'],count_bounds=list(bounds('MMMU',(1,1,1,1))),value_bounds=list(bounds('MMMU',WEIGHTS)),shared_loss_worlds=1,disjoint_loss_worlds=3,worlds=4),mismatches=0)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
