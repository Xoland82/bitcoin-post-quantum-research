#!/usr/bin/env python3
"""Finite synthetic benign migration model; no crypto, network, or external dependencies."""
from fractions import Fraction as F
from itertools import product
import json, sys

# Two safe actions; fixed but hidden regime chosen once. Conditional on regime,
# each attempt succeeds with the specified probability, otherwise safely waits.
# Success terminates; before success there is only one possible observation (wait).
# Deterministic policies are therefore action sequences along the all-wait history.
levels = (F(0), F(1,2), F(1))
regimes = tuple(product(levels, repeat=2))

def value(seq, regime):
    failure = F(1)
    for a in seq:
        failure *= 1-regime[a]
    return 1-failure

def static_enum(pair, d):
    return max(min(value(seq, r) for r in pair) for seq in product(range(2),repeat=d))

def static_counts(pair, d):
    return max(min(1-(1-r[0])**k*(1-r[1])**(d-k) for r in pair) for k in range(d+1))

def rectangular(pair,d):
    q=max(min(r[a] for r in pair) for a in range(2))
    return 1-(1-q)**d

def clairvoyant(pair,d):
    return min(1-(1-max(r))**d for r in pair)

def run():
    rows=[]
    for d in range(7):
        n=gap=upper_gap=0
        max_gap=F(0)
        for pair in product(regimes,repeat=2):
            v=static_enum(pair,d); w=static_counts(pair,d)
            lo=rectangular(pair,d); hi=clairvoyant(pair,d)
            assert v==w and lo<=v<=hi,(pair,d,v,w,lo,hi)
            n+=1; gap+=lo<v; upper_gap+=v<hi; max_gap=max(max_gap,v-lo)
        rows.append(dict(horizon=d,ordered_regime_pairs=n,strict_static_over_rectangular=gap,strict_clairvoyant_over_static=upper_gap,max_static_rectangular_gap=str(max_gap)))
    pair=((F(1),F(0)),(F(0),F(1)))
    crossed=[dict(horizon=d,static=str(static_enum(pair,d)),rectangular=str(rectangular(pair,d)),clairvoyant=str(clairvoyant(pair,d))) for d in range(3)]
    # Marginal 95% per attempt is not a conditional 95% progress bound.
    p=F(19,20); d=10
    persistent=p # latent state good with probability p; otherwise all attempts fail
    conditional=1-(1-p)**d
    # Safety: unobserved modes require common admissible safe action, not per-mode choice.
    safe_menus=({0},{1}); assert not set.intersection(*safe_menus)
    return dict(python=sys.version.split()[0],scope='synthetic finite deterministic-policy model; no cryptographic or Bitcoin runtime claims',rows=rows,total_comparisons=sum(r['ordered_regime_pairs'] for r in rows),mismatches=0,crossed_regimes=crossed,marginal_counterexample=dict(horizon=d,persistent=str(persistent),conditional=str(conditional)),hidden_safety=dict(per_mode_safe_actions=[[0],[1]],common_safe_actions=[]))

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
