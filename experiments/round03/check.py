#!/usr/bin/env python3
"""Abstract finite monotone authorization policies only.
No cryptographic operations, network, keys, or third-party data. Python stdlib.
B = possible unauthorized coalitions, G = available legitimate coalitions.
Feasibility iff no G is a subset of any B, for nonempty scenario families.
"""
import json, sys, itertools

def subset(a,b):
    return a & b == a

def monotone_policies(n):
    N=1<<n
    return [p for p in range(1<<N)
            if all(not(p>>s&1) or all(p>>t&1 for t in range(N) if subset(s,t)) for s in range(N))]

def feasible_brute(policies,b,g):
    return any(not(p&b) and (p&g)==g for p in policies)

def check(n):
    N=1<<n
    policies=monotone_policies(n)
    family_range=range(1,1<<N)
    members={f:[s for s in range(N) if f>>s&1] for f in family_range}
    upper=[sum(1<<t for t in range(N) if subset(s,t)) for s in range(N)]
    rows=possible=impossible=0
    for g,gs in members.items():
        canonical=0
        for s in gs: canonical |= upper[s]
        for b,bs in members.items():
            formula=all(not subset(s,t) for s in gs for t in bs)
            oracle=feasible_brute(policies,b,g)
            witness=not(canonical&b) and canonical&g==g
            assert formula==oracle==witness,(n,b,g)
            rows+=1
            possible+=formula
            impossible+=not formula
    return dict(n=n,monotone_policies=len(policies),scenario_pairs=rows,feasible=possible,infeasible=impossible,mismatches=0)

def example():
    labels='ABCD'; n=len(labels)
    def mask(s): return sum(1<<labels.index(x) for x in s)
    B=list(map(mask,['AB','C','D']))
    G=list(map(mask,['CD','AC','BD']))
    valid=lambda s: any(subset(g,s) for g in G)
    assert all(not valid(b) for b in B) and all(valid(g) for g in G)
    thresholds=[k for k in range(1,n+1) if all(b.bit_count()<k for b in B) and all(g.bit_count()>=k for g in G)]
    assert not thresholds
    return dict(domains=list(labels),bad=['AB','C','D'],available=['CD','AC','BD'],minimal_paths=['CD','AC','BD'],feasible_uniform_thresholds=thresholds,scenario_specific_policy_pass=True)

if __name__=='__main__':
    results=[check(n) for n in (1,2,3)]
    print(json.dumps(dict(python=sys.version.split()[0],scope='finite abstract Boolean access policies, not cryptographic security',results=results,total_scenario_pairs=sum(r['scenario_pairs'] for r in results),total_mismatches=sum(r['mismatches'] for r in results),example=example()),indent=2))
