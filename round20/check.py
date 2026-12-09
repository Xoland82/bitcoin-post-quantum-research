"""Synthetic migration flow bounds: no Bitcoin execution or identity inference."""
from collections import deque
from itertools import product
import json, sys

# Directed acyclic graph: split S, branch A, merge M, frontier P/R and fee sinks.
# Each terminal has a distinct node. Source capacities encode fixed cohort supply.
def maxflow(edges):
    cap = {}
    adj = {}
    for u,v,c in edges:
        assert c >= 0 and (u,v) not in cap and (v,u) not in cap
        cap[u,v] = c; cap[v,u] = 0
        adj.setdefault(u,[]).append(v); adj.setdefault(v,[]).append(u)
    value = 0
    while True:
        parent = {'src':None}; queue = deque(['src'])
        while queue and 'sink' not in parent:
            u = queue.popleft()
            for v in adj.get(u,[]):
                if v not in parent and cap[u,v] > 0:
                    parent[v] = u; queue.append(v)
        if 'sink' not in parent: return value
        path = []; v = 'sink'
        while parent[v] is not None:
            u = parent[v]; path.append((u,v)); v = u
        d = min(cap[e] for e in path)
        for u,v in path: cap[u,v] -= d; cap[v,u] += d
        value += d

def graph(t,c,a,f0,f1,e,d,p,f2):
    b = t-a-f0; q = t-f0-f1+e-p-f2
    edges = [('src','S',c),('src','M',d),('S','A',a),('S','B',b),
             ('S','F0',f0),('A','M',a-f1),('A','F1',f1),('B','M',b),
             ('M','P',p),('M','R',q),('M','F2',f2)]
    return edges, {'P':p,'R':q,'F0':f0,'F1':f1,'F2':f2}

def solve(edges, terminals, selected):
    return maxflow(edges + [(v,'sink',n) for v,n in terminals.items() if v in selected])

def enumerate_histories(t,c,a,f0,f1,e,d,p,f2):
    b = t-a-f0; q = t-f0-f1+e-p-f2
    for x,y in product(range(a+1),range(b+1)):
        z = c-x-y
        if not 0 <= z <= f0: continue
        for k in range(f1+1):
            if not 0 <= x-k <= a-f1: continue
            m = x-k+y+d
            for u,v in product(range(p+1),range(q+1)):
                w = m-u-v
                if 0 <= w <= f2:
                    assert u+v+z+k+w == c+d
                    yield (u,v,z,k,w)

def run():
    cases = histories = comparisons = ambiguous = 0
    for t in range(1,5):
        for c in range(t+1):
            for a in range(t+1):
                for f0 in range(t-a+1):
                    for f1 in range(a+1):
                        for e in range(3):
                            for d in range(e+1):
                                total = t-f0-f1+e
                                for p in range(total+1):
                                    for f2 in range(total-p+1):
                                        args = (t,c,a,f0,f1,e,d,p,f2)
                                        edges, terminals = graph(*args)
                                        hs = list(enumerate_histories(*args))
                                        assert hs and solve(edges,terminals,terminals) == c+d
                                        cases += 1; histories += len(hs)
                                        # Three different terminal objectives, including combined fees.
                                        for selected in ({'P'},{'F0','F1','F2'},{'P','R'}):
                                            upper = solve(edges,terminals,selected)
                                            lower = c+d-solve(edges,terminals,set(terminals)-selected)
                                            vals = [sum(v for k,v in zip(terminals,h) if k in selected) for h in hs]
                                            assert (lower,upper) == (min(vals),max(vals))
                                            comparisons += 1
                                            if selected == {'P'}: ambiguous += lower != upper
    # A bottleneck can tighten a naive aggregate upper bound.
    args = (4,4,4,0,2,2,0,4,0)
    edges, terminals = graph(*args)
    hi = solve(edges,terminals,{'P'})
    lo = 4-solve(edges,terminals,set(terminals)-{'P'})
    assert (lo,hi) == (2,2)
    return dict(python=sys.version.split()[0],scope='synthetic DAG integer cohort flows; no Bitcoin execution',graph_cases=cases,compatible_histories=histories,objective_interval_comparisons=comparisons,ambiguous_target_cases=ambiguous,bottleneck_control=dict(cohort=4,target_capacity=4,naive_upper=4,global_interval=[lo,hi]),mismatches=0)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
