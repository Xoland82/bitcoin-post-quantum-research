"""Synthetic complete-tree commitment check; not Bitcoin script or consensus."""
import hashlib,json
from itertools import combinations
P=((0,2),(0,3),(1,2),(1,3))
MODES={1:(P[0],),2:(P[0],P[3]),3:P}
def h(tag,data):
    t=hashlib.sha256(tag).digest()
    return hashlib.sha256(t+t+data).digest()
def leaf(pair,digest):
    return h(b'C1/Leaf',digest+bytes(pair))
def root(leaves):
    if len(leaves) not in (1,2,4): raise ValueError('tree size')
    while len(leaves)>1:
        leaves=[h(b'C1/Branch',b''.join(sorted((a,b)))) for a,b in zip(leaves[::2],leaves[1::2])]
    return leaves[0]
def expected(mode,digest):
    return root([leaf(p,digest) for p in MODES[mode]])
def run():
    cases=accepted=0
    for mode,paths in MODES.items():
        d=hashlib.sha384(bytes([mode])).digest()+hashlib.shake_256(bytes([mode])).digest(48)
        wanted=expected(mode,d)
        universe=[leaf(p,d) for p in P]+[h(b'C1/Other',d)]
        for n in (1,2,4):
            for ls in combinations(universe,n):
                actual=root(list(ls))==wanted
                oracle=tuple(ls)==tuple(leaf(p,d) for p in paths)
                assert actual==oracle
                cases+=1; accepted+=actual
        # All intended paths contain a slot from both families.
        assert all(a in (0,1) and b in (2,3) for a,b in paths)
    return dict(scope='synthetic hash tree, no Bitcoin execution',tree_cases=cases,accepted=accepted,rejected=cases-accepted,root_bytes=32,mismatches=0)
if __name__=='__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
