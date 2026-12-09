#!/usr/bin/env python3
"""Finite toy migration game: no cryptography, network, keys or Bitcoin execution."""
import itertools, json, sys
S = {0, 1, 2}
SAFE = {0, 1}
TARGET = {1}
D = 6
OUTCOMES = [frozenset(s for s in S if mask & (1 << s)) for mask in range(8)]
MENUS = [tuple((duration, succ) for duration, succ in zip((1, 2), pair) if succ)
         for pair in itertools.product(OUTCOMES, repeat=2)]

def invariant(arena, allowed):
    x = set(allowed)
    while True:
        y = {s for s in x if any(succ <= x for _, succ in arena[s])}
        if y == x: return x
        x = y

def bounded(arena, h):
    layers = [set(h)]
    for d in range(1, D + 1):
        layers.append(set(h) | {s for s in SAFE if any(c <= d and succ <= layers[d-c]
                      for c, succ in arena[s])})
    return layers

def strategy_oracle(arena, start, deadline):
    # Enumerate stationary action selections. For positive integral durations,
    # an optimal reach-and-stay policy exists in this finite fully observed model.
    # Independently inspect all paths under each policy; cycles before target lose.
    def walk(s, policy, remaining, visiting):
        if s not in SAFE or remaining < 0: return False
        if s in TARGET:
            # Target is singleton: a nonempty action leading only to itself suffices.
            return policy[s] is not None and policy[s][1] == TARGET
        if s in visiting or policy[s] is None: return False
        c, succ = policy[s]
        return all(walk(t, policy, remaining-c, visiting | {s}) for t in succ)
    return any(walk(start, policy, deadline, set()) for policy in
               itertools.product(*(arena[s] or (None,) for s in (0, 1, 2))))

def main():
    counts = [0]*(D+1); cases = comparisons = 0
    for a0,a1 in itertools.product(MENUS, repeat=2):
        arena = (a0,a1,())
        h = invariant(arena,TARGET)
        layers = bounded(arena,h)
        for d,layer in enumerate(layers):
            for s in S:
                expected = strategy_oracle(arena,s,d)
                if (s in layer) != expected: raise AssertionError((arena,s,d))
                comparisons += 1
            if 0 in layer: counts[d]+=1
            if d and not layers[d-1] <= layer: raise AssertionError('nonmonotone')
        cases += 1
    examples={
      'one_unit': (((1,frozenset({1})),),((1,frozenset({1})),),()),
      'two_units': (((2,frozenset({1})),),((1,frozenset({1})),),()),
      'unbounded_stall': (((1,frozenset({0,1})),),((1,frozenset({1})),),()),
      'unsafe_branch': (((1,frozenset({1,2})),),((1,frozenset({1})),),()),
      'unstable_target': (((1,frozenset({1})),),((1,frozenset({0})),),())}
    minima={name:next((d for d,layer in enumerate(bounded(a,invariant(a,TARGET))) if 0 in layer),None) for name,a in examples.items()}
    if minima != {'one_unit':1,'two_units':2,'unbounded_stall':None,'unsafe_branch':None,'unstable_target':None}: raise AssertionError(minima)
    print(json.dumps({'python':sys.version.split()[0],'scope':'three-state abstract finite reach-and-stay games; fixed positive action durations; no Bitcoin or cryptographic testing','arenas':cases,'deadline_range':list(range(D+1)),'comparisons':comparisons,'mismatches':0,'initial_state_winning_by_deadline':counts,'example_minimum_deadlines':minima},indent=2))
if __name__=='__main__': main()
