import itertools as it
import json
import platform

U = frozenset(range(3))
INTERVALS = tuple(frozenset(range(a,b+1)) for a in range(3) for b in range(a,3))

def feasible(groups, f):
    domain_sets = [U.intersection(*rows) for rows in groups]
    return frozenset(x for x in U if sum(x not in s for s in domain_sets) <= f)

def oracle(groups, f):
    possible = set()
    for honest in it.combinations(groups, len(groups)-f):
        possible.update(U.intersection(*(row for group in honest for row in group)))
    return frozenset(possible)

def verdict(p):
    if not p: return 'INCONSISTENT'
    if min(p) >= 1: return 'SUPPORTED'
    if max(p) < 1: return 'REFUTED'
    return 'INDETERMINATE'

def main():
    out = {'schema':'g1-migration-observation-v1','python':platform.python_version(), 'fault_budgets':{}}
    for f in (0,1):
        checks = mismatch = duplicate_checks = duplicate_mismatch = 0
        counts = dict.fromkeys(('INCONSISTENT','SUPPORTED','REFUTED','INDETERMINATE'),0)
        for a,b,c,d,e in it.product(INTERVALS, repeat=5):
            groups = ((a,b,c),(d,),(e,))
            p = feasible(groups,f)
            mismatch += p != oracle(groups,f)
            counts[verdict(p)] += 1
            checks += 1
        for a,b,c in it.product(INTERVALS, repeat=3):
            duplicate_mismatch += feasible(((a,),(b,),(c,)),f) != feasible(((a,a,a),(b,),(c,)),f)
            duplicate_checks += 1
        assert mismatch == duplicate_mismatch == 0
        out['fault_budgets'][str(f)] = dict(cases=checks, oracle_mismatches=mismatch, determinations=counts, duplicate_checks=duplicate_checks, duplicate_mismatches=duplicate_mismatch)
    # One reporting domain supplies three identical incorrect reports; another
    # supplies the actual value 0; a third is uninformative. At most one domain
    # is faulty. Counting rows rather than domains is an invalid assumption.
    groups = ((frozenset({2}),)*3,(frozenset({0}),),(U,))
    correct = feasible(groups,1)
    naive = feasible(tuple((row,) for g in groups for row in g),1)
    out['shared_domain_control'] = {'actual_synthetic_value':0,'domain_feasible':sorted(correct),'domain_verdict':verdict(correct),'row_feasible':sorted(naive),'row_verdict':verdict(naive)}
    assert 0 in correct and verdict(correct)=='INDETERMINATE'
    assert 0 not in naive and verdict(naive)=='SUPPORTED'
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__ == '__main__':
    main()
