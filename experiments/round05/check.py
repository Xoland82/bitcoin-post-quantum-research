import itertools, json, sys
# 0 = initial, 1 = target, 2 = unsafe. Action = nonempty possible successor set.
S={0,1}; G={1}; universe=set(range(3))
actions=[frozenset(i for i in universe if mask>>i&1) for mask in range(1,8)]
menus=[[a for i,a in enumerate(actions) if m>>i&1] for m in range(128)]
def pre(arena,X):
    return {s for s in S if any(a<=X for a in arena[s])}
def invariant(arena,domain):
    X=set(domain)
    while True:
        Y=domain & pre(arena,X)
        if X==Y:return X
        X=Y
def solve(arena):
    W=invariant(arena,S); H=invariant(arena,G); R=set(H); rank={s:0 for s in H}
    i=0
    while True:
        Y=R | (W & pre(arena,R))
        if Y==R:return W,H,R,rank
        i+=1
        rank.update({s:i for s in Y-R});R=Y
# Independent oracle: enumerate stationary action choices and inspect all reachable nodes
# and non-target cycles directly. None is a deadlock, hence not safe indefinitely.
def oracle(arena):
    w=set(); h=set(); r=set()
    for a,b in itertools.product(arena[0] or [None],arena[1] or [None]):
        choices=[a,b,None]
        for start in S:
            seen=set(); todo=[start]; valid=True
            while todo:
                x=todo.pop()
                if x in seen:continue
                seen.add(x)
                if x not in S or choices[x] is None:
                    valid=False;break
                todo.extend(choices[x]-seen)
            if not valid:continue
            w.add(start)
            if seen<=G:h.add(start)
            # singleton non-goal safe node 0: a reachable self-loop permits endless delay.
            # target must remain in G once reached (not just eventually by chance).
            if 1 in seen and choices[1]<={1} and (0 not in seen or 0 not in choices[0]):r.add(start)
    return w,h,r
counts=dict(arenas=0,initial_safe=0,initial_winning=0,safe_but_no_migration=0,mismatches=0)
for a,b in itertools.product(menus,repeat=2):
    arena=[a,b,[]];W,H,R,rank=solve(arena);expected=oracle(arena)
    if (W,H,R)!=expected:raise AssertionError((a,b,W,H,R,expected))
    counts['arenas']+=1;counts['initial_safe']+=0 in W;counts['initial_winning']+=0 in R;counts['safe_but_no_migration']+=0 in W-R
    for s in R-H:
        if not any(t<=R and all(rank[x]<rank[s] for x in t) for t in arena[s]):raise AssertionError('rank')
examples={}
for name,ar in [('safe_stall',[[{0},{0,1}],[{1}],[]]),('guaranteed_progress',[[{0},{1}],[{1}],[]]),('unsafe_transition',[[{0},{1,2}],[{1}],[]]),('unstable_target',[[{1}],[{0}],[]])]:
    W,H,R,rank=solve(ar);examples[name]={'W':sorted(W),'H':sorted(H),'R':sorted(R),'rank':rank}
print(json.dumps({'python':sys.version.split()[0],'scope':'exhaustive abstract three-state arenas, no cryptography','counts':counts,'examples':examples},indent=2))
