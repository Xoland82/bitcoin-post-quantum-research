"""Synthetic integer value-flow bounds; no Bitcoin execution or identity inference."""
from itertools import product
import json, sys

def bounds(cohort, total, target):
    return max(0, cohort - (total - target)), min(cohort, target)

def run():
    cases = allocations = checks = ambiguous = 0
    for total in range(1, 13):
        for cohort in range(total + 1):
            for target in range(total + 1):
                for fee in range(total - target + 1):
                    residual = total - target - fee
                    feasible = [(a,b,cohort-a-b) for a,b in product(range(target+1),range(residual+1))
                                if 0 <= cohort-a-b <= fee]
                    assert feasible
                    allocations += len(feasible)
                    for i,capacity in enumerate((target,residual,fee)):
                        observed = [x[i] for x in feasible]
                        assert bounds(cohort,total,capacity) == (min(observed),max(observed))
                        assert set(observed) == set(range(min(observed),max(observed)+1))
                        checks += 1
                    ambiguous += len({x[0] for x in feasible}) > 1
                    cases += 1
    # Same cohort can flow to either child; separate upper bounds are not additive.
    split = [(a,4-a) for a in range(5)]
    assert sum(max(x[i] for x in split) for i in (0,1)) == 8
    assert max(sum(x) for x in split) == 4
    # A second transaction spends child 0 to a target of capacity 3 and fee 1.
    histories = [(a,b,t,a-t) for a,b in split for t in range(4) if 0 <= a-t <= 1]
    assert all(t+b+f == 4 for a,b,t,f in histories)
    assert (min(t for a,b,t,f in histories),max(t for a,b,t,f in histories)) == (0,3)
    # Merge both remaining children into one output, with no additional fee.
    merged = [t+b for a,b,t,f in histories]
    assert (min(merged),max(merged)) == (3,4)
    assert all(t+b+f == 4 for a,b,t,f in histories)
    return dict(python=sys.version.split()[0],scope='synthetic integer allocations; no Bitcoin execution',transaction_cases=cases,feasible_allocations=allocations,interval_checks=checks,ambiguous_target_cases=ambiguous,split_merge_control=dict(cohort=4,independent_child_upper_sum=8,joint_upper=4,two_step_histories=len(histories),target_interval=[0,3],merged_interval=[min(merged),max(merged)]),mismatches=0)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
