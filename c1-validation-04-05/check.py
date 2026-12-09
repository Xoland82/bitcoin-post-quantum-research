"""Synthetic anchored view and signed intent fixture, not Bitcoin consensus."""
import hashlib, json, struct, subprocess, tempfile, sys
from pathlib import Path
from itertools import product

def h(x): return hashlib.sha256(x).digest()
def parent(value, root): return b'LAB-PARENT\x01'+struct.pack('>Q',value)+root
def point(raw): return h(h(raw))+bytes(4)
def view(tip, p, value, root, status):
    return b'LAB-VIEW\x01'+tip+p+struct.pack('>Q',value)+root+bytes([status])
def resolve(raw, anchor, p, previous):
    if len(raw)!=118 or h(raw)!=anchor or raw[:9]!=b'LAB-VIEW\x01': return None
    if raw[41:77]!=p or point(previous)!=p or raw[-1]!=1: return None
    if previous!=parent(int.from_bytes(raw[77:85],'big'),raw[85:117]): return None
    return raw[77:117]
def message(chain, epoch, p, coin, seq, outputs, lock, path):
    return (b'C1-INTENT\x01'+chain+struct.pack('>I',epoch)+p+coin+struct.pack('>I',seq)
            +bytes([len(outputs)])+b''.join(struct.pack('>QH',v,len(s))+s for v,s in outputs)
            +struct.pack('>I',lock)+bytes(path))
def run():
    counts={}
    def check(n,a,b):
        assert a==b,n
        counts[n]=counts.get(n,0)+1
    root=h(b'synthetic policy root'); previous=parent(1000,root); p=point(previous)
    old=view(b'A'*32,p,1000,root,1); current=view(b'B'*32,p,1000,root,1)
    spent=view(b'C'*32,p,1000,root,2)
    coin=struct.pack('>Q',1000)+root
    check('old_valid',resolve(old,h(old),p,previous),coin)
    check('current_valid',resolve(current,h(current),p,previous),coin)
    check('stale_view',resolve(old,h(current),p,previous),None)
    check('spent_current',resolve(spent,h(spent),p,previous),None)
    check('wrong_parent',resolve(current,h(current),p,parent(1001,root)),None)
    check('wrong_outpoint',resolve(current,h(current),bytes(36),previous),None)
    for i in range(len(current)):
        changed=current[:i]+bytes([current[i]^1])+current[i+1:]
        check('view_mutation',resolve(changed,h(current),p,previous),None)
    # Even a trusted snapshot can disagree with the parent bytes.
    for value,rt in ((1001,root),(1000,bytes(32))):
        x=view(b'B'*32,p,value,rt,1)
        check('parent_inconsistency',resolve(x,h(x),p,previous),None)
    # Authenticity is relative to the independently supplied anchor; self-anchoring is not freshness.
    check('self_anchor_control',resolve(old,h(old),p,previous),coin)
    args=(b'N'*32,1,p,coin,7,((400,b'X'),(500,b'Y')),0,(0,2))
    raw=message(*args)
    mutations=((0,b'M'*32),(1,2),(2,bytes(36)),(3,struct.pack('>Q',1001)+root),
               (3,struct.pack('>Q',1000)+bytes(32)),(4,8),(5,((401,b'X'),(499,b'Y'))),
               (5,((500,b'Y'),(400,b'X'))),(5,((400,b'Z'),(500,b'Y'))),(6,1),(7,(1,2)))
    def cmd(*a): return subprocess.run(['openssl',*map(str,a)],capture_output=True,timeout=60)
    def req(*a):
        x=cmd(*a); x.check_returncode(); return x.stdout
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp); m=d/'m'; s=d/'s'
        for i,alg in enumerate(('ML-DSA-65','SLH-DSA-SHA2-192s')):
            k=d/f'k{i}'; pub=d/f'p{i}'
            req('genpkey','-algorithm',alg,'-out',k); req('pkey','-in',k,'-pubout','-out',pub)
            m.write_bytes(raw); req('pkeyutl','-sign','-rawin','-inkey',k,'-in',m,'-out',s)
            def verify(x):
                m.write_bytes(x); r=cmd('pkeyutl','-verify','-rawin','-pubin','-inkey',pub,'-in',m,'-sigfile',s)
                if r.returncode==1 and b'Verification Failure' in r.stdout+r.stderr: return False
                r.check_returncode(); return True
            check('valid_signature',verify(raw),True)
            for j,v in mutations:
                a=list(args); a[j]=v; changed=message(*a)
                check('changed_signed_field',verify(changed),False)
            check('valid_after_negative',verify(raw),True)
    # Exact first-divergence implication for a fixed four-leaf binary tree with framed leaf values.
    # Toy exhaustive structural oracle: equality of roots of different trees implies some local hash collision.
    def tree(v):
        leaves=[h(b'L'+bytes([i,x])) for i,x in enumerate(v)]
        nodes=[h(b'B'+leaves[i]+leaves[i+1]) for i in (0,2)]
        return leaves,nodes,h(b'B'+b''.join(nodes))
    trees=[(v,tree(v)) for v in product(range(3),repeat=4)]
    for a,ta in trees:
        for b,tb in trees:
            check('tree_fixture_equality',ta[2]==tb[2],a==b)
    return dict(python=sys.version.split()[0],openssl=req('version').decode().strip(),scope='synthetic pinned-view and separate real signature checks; not Bitcoin validation',checks=counts,total=sum(counts.values()),mismatches=0)
if __name__=='__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
