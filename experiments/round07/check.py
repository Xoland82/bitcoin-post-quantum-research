#!/usr/bin/env python3
"""Finite robust reachability under hard support-based safety; no cryptography/network.
Four states: 0,1 pending; 2 stable goal; 3 unsafe. Probability weights /4.
Rectangular, adaptive uncertainty; unit steps; full observation; finite horizon.
"""
import itertools as it
import json, sys
from functools import lru_cache

S=range(4); SAFE={0,1,2}; H={2}; Q=4

def det(s): return tuple(Q if t==s else 0 for t in S)
TYPES=((), (det(0),), (det(1),), (det(2),),
       ((3,0,1,0),(1,0,3,0)), ((0,3,1,0),(0,1,3,0)),
       ((0,0,3,1),))

def support(action): return {t for p in action for t in S if p[t]}
def invariant(arena):
    w=set(SAFE)
    while True:
        x={s for s in w if any(a and support(a)<=w for a in arena[s])}
        if x==w: return w
        w=x

def permitted(arena,w,s):
    return tuple(a for a in arena[s] if a and support(a)<=w)

def solve(arena, horizon):
    w=invariant(arena)
    layers=[tuple(int(s in H) for s in S)]
    for d in range(1,horizon+1):
        prev=layers[-1]
        layers.append(tuple(Q**d if s in H else
            max((min(sum(p[t]*prev[t] for t in S) for p in a)
                 for a in permitted(arena,w,s)),default=0) if s in w else 0 for s in S))
    return w,layers

def oracle_invariant(arena):
    # Independent method: enumerate deterministic stationary action assignments,
    # then check the full reachable support graph from each safe start.
    won=set()
    choices=[tuple(a for a in arena[s] if a) or ((),) for s in S]
    for pol in it.product(*choices):
        for start in SAFE:
            seen=set(); todo=[start]; ok=True
            while todo:
                s=todo.pop()
                if s in seen: continue
                if s not in SAFE or not pol[s]: ok=False; break
                seen.add(s)
                todo.extend(t for p in pol[s] for t in S if p[t] and t not in seen)
            if ok: won.add(start)
    return won

def oracle(arena,w,d):
    # Enumerate all time-dependent deterministic policies, rather than optimize
    # actions during backward recursion. Evaluate each policy's worst tree.
    opts=[permitted(arena,w,s) or ((),) for s in (0,1)]
    best=[0,0,Q**d,0]
    for flat in it.product(*(opts*(d))):
        @lru_cache(None)
        def tree(s,k):
            if s==2: return Q**k
            if k==0 or s not in w: return 0
            a=flat[2*(k-1)+s]
            if not a: return 0
            return min(sum(p[t]*tree(t,k-1) for t in S if p[t]) for p in a)
        for s in (0,1): best[s]=max(best[s],tree(s,d))
    return tuple(best)

def main():
    horizon=3; models=checks=winchecks=mismatch=0; counts=[]
    counts=[{'positive':0,'certain':0} for _ in range(horizon+1)]
    for ids in it.product(range(len(TYPES)),repeat=4):
        arena=((TYPES[ids[0]],TYPES[ids[1]]),(TYPES[ids[2]],TYPES[ids[3]]),((det(2),),),())
        w, layers=solve(arena,horizon); ow=oracle_invariant(arena)
        winchecks+=len(S); assert w==ow,(ids,w,ow)
        models+=1
        for d,layer in enumerate(layers):
            want=oracle(arena,ow,d)
            for s in S:
                checks+=1; assert layer[s]==want[s],(ids,d,s,layer,want)
                if d: assert layer[s]>=Q*layers[d-1][s]
            counts[d]['positive']+=layer[0]>0
            counts[d]['certain']+=layer[0]==Q**d
    # A safe but uncertain completion, versus a risky shortcut: unsafe support excluded.
    fixture=((TYPES[4],TYPES[6]),(TYPES[2],),((det(2),),),())
    w,v=solve(fixture,8)
    assert all(v[d][0]==Q**d-3**d for d in range(9))
    risky_only=((TYPES[6],),(TYPES[2],),((det(2),),),())
    rw,rv=solve(risky_only,3); assert 0 not in rw and all(row[0]==0 for row in rv)
    out=dict(python=sys.version.split()[0],scope='finite abstract robust MDP, not cryptographic security',
        arenas=models,safety_membership_comparisons=winchecks,reachability_comparisons=checks,mismatches=mismatch,
        horizons=counts,fixture={'safe_states':sorted(w),'denominator_base':Q,'numerators':[row[0] for row in v],
        'risky_only_safe_states':sorted(rw),'risky_only_numerators':[row[0] for row in rv]},
        assumptions=['unit steps','finite exact rational distributions','adaptive rectangular uncertainty','full observation','stable goal','support-based hard safety'])
    print(json.dumps(out,indent=2))
if __name__=='__main__':
    assert __debug__, 'run with assertions enabled'
    main()
