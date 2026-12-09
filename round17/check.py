"""Finite prefix-transition model; not Bitcoin consensus or cryptography."""
from collections import deque
import json, sys

CAP = 6
ACTIVATION = 2
# State (height, inclusion height); 0 denotes no migration in the prefix.
# Block identity and accumulated work are deliberately outside the abstraction.
def graph(floor, rollback):
    states = {(h,m) for h in range(floor,CAP+1)
              for m in (0,*range(ACTIVATION,h+1))}
    edges = {}
    for h,m in sorted(states):
        out = {(h,m)}  # no progress is permitted
        if h < CAP:
            out.add((h+1,m))
            if not m and h+1 >= ACTIVATION:
                out.add((h+1,h+1))
        for d in range(1,min(rollback,h-floor)+1):
            out.add((h-d,m if m <= h-d else 0))
        assert out <= states
        edges[h,m] = out
    return edges

def stable(edges):
    target = {s for s in edges if s[1]}
    keep = set(target)
    while True:
        nxt = {s for s in keep if edges[s] <= keep}
        if nxt == keep:
            return keep
        keep = nxt

def loss_distance(edges,start):
    queue = deque([(start,0)])
    seen = {start}
    while queue:
        s,d = queue.popleft()
        if not s[1]:
            return d
        for t in sorted(edges[s]-seen):
            seen.add(t)
            queue.append((t,d+1))
    return None

def run():
    summaries = []
    comparisons = 0
    for floor in range(CAP+1):
        for rollback in (0,1,2):
            edges = graph(floor,rollback)
            keep = stable(edges)
            false_depth = 0
            for s in edges:
                h,m = s
                distance = loss_distance(edges,s)
                expected = bool(m and (rollback == 0 or m <= floor))
                assert (s in keep) == (distance is None) == expected
                comparisons += 1
                if m and h-m+1 >= 3 and s not in keep:
                    false_depth += 1
            summaries.append(dict(floor=floor,rollback_per_step=rollback,
                states=len(edges),edges=sum(map(len,edges.values())),
                included=sum(bool(s[1]) for s in edges),stable=len(keep),
                depth3_but_not_stable=false_depth))
    # Three confirmations can be lost through successive one-block rollbacks.
    edges = graph(0,1)
    trace = [(4,2),(3,2),(2,2),(1,0)]
    assert all(t in edges[s] for s,t in zip(trace,trace[1:]))
    assert loss_distance(edges,trace[0]) == 3
    assert loss_distance(graph(2,1),trace[0]) is None
    # The activation threshold is a toy height rule, not a Bitcoin deployment.
    assert trace[-1][0] < ACTIVATION
    return dict(python=sys.version.split()[0],scope='finite synthetic prefix transitions; no Bitcoin execution',
        height_cap=CAP,activation_height=ACTIVATION,graphs=len(summaries),
        state_comparisons=comparisons,edge_count=sum(r['edges'] for r in summaries),
        included_state_cases=sum(r['included'] for r in summaries),
        stable_state_cases=sum(r['stable'] for r in summaries),
        depth3_but_not_stable=sum(r['depth3_but_not_stable'] for r in summaries),
        example_trace=trace,example_loss_distance=3,anchored_loss_distance=None,
        mismatches=0,graphs_detail=summaries)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
