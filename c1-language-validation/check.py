"""Offline policy-bound signatures and finite cross-language semantics, not Bitcoin."""
import hashlib,json,struct,subprocess,tempfile,sys
from pathlib import Path
from itertools import product
PAIRS=tuple(product(range(2),range(2,4)))
ALGS=('ML-DSA-65',)*2+('SLH-DSA-SHA2-192s',)*2
SIZES=(3309,3309,16224,16224)
def H(x): return hashlib.sha256(x).digest()
def frame(x): return struct.pack('>I',len(x))+x
def policy(s):
    if not 1<=s<=15: raise ValueError('selector')
    return b'PQ\x01'+bytes([s])
def root(s,keys): return H(b'PQL-LAB-POLICY\x01'+policy(s)+b''.join(map(frame,keys)))
def intent(r,pair,tx): return b'PQL-LAB-INTENT\x01'+r+bytes(pair)+frame(tx)
def evaluate(s,v):
    if not 1<=s<=15: return -1
    return int(any(s>>i&1 and v>>a&1 and v>>b&1 for i,(a,b) in enumerate(PAIRS)))
def run():
    counts={}
    def check(n,a,b):
        assert a==b,(n,a,b)
        counts[n]=counts.get(n,0)+1
    def cmd(*a): return subprocess.run(list(map(str,a)),capture_output=True,timeout=60)
    def req(*a):
        r=cmd(*a);r.check_returncode();return r.stdout
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp); exe=d/'eval'; m=d/'message'; sig=d/'sig'; pub=d/'pub'
        req('gcc','-std=c11','-Wall','-Wextra','-Werror','-O2',Path(__file__).with_name('evaluator.c'),'-o',exe)
        rows=req(exe).decode().splitlines(); assert len(rows)==4096
        for i,line in enumerate(rows):
            s,v,x=map(int,line.split()); assert (s,v)==divmod(i,16)
            check('cross_language',x,evaluate(s,v))
        for s in range(1,16):
            for v in range(16):
                check('mandatory_family',not evaluate(s,v) or bool(v&3 and v&12),True)
                for w in range(16):
                    if v&w==v: check('monotonicity',evaluate(s,v)<=evaluate(s,w),True)
        keys=[]
        for i,alg in enumerate(ALGS):
            req('openssl','genpkey','-algorithm',alg,'-out',d/f'k{i}')
            keys.append(req('openssl','pkey','-in',d/f'k{i}','-pubout','-outform','DER'))
        keys=tuple(keys); assert len(set(keys))==4
        # A supplied trusted root and fresh/unspent flag model an external consensus boundary.
        def sign(i,msg):
            m.write_bytes(msg);req('openssl','pkeyutl','-sign','-rawin','-inkey',d/f'k{i}','-in',m,'-out',sig)
            return sig.read_bytes()
        def valid(s,opening,reference,pair,tx,sigs,unspent=True):
            if not 1<=s<=15 or pair not in PAIRS or len(opening)!=4 or len(sigs)!=2 or not unspent: return False
            if not s>>PAIRS.index(pair)&1 or root(s,opening)!=reference: return False
            # This fixture permits only the known lab key encodings, not arbitrary supplied keys.
            if opening!=keys: return False
            m.write_bytes(intent(reference,pair,tx));v=0
            for i,z in zip(pair,sigs):
                if len(z)!=SIZES[i]: return False
                pub.write_bytes(opening[i]);sig.write_bytes(z)
                p=cmd('openssl','pkeyutl','-verify','-rawin','-pubin','-keyform','DER','-inkey',pub,'-in',m,'-sigfile',sig)
                if p.returncode==1 and b'Verification Failure' in p.stdout+p.stderr: return False
                p.check_returncode();v|=1<<i
            return evaluate(s,v)==1
        tx=b'fixed synthetic full intent placeholder';r=root(15,keys)
        for pair in PAIRS:
            z=tuple(sign(i,intent(r,pair,tx)) for i in pair)
            check('valid_pair',valid(15,keys,r,pair,tx,z),True)
            check('wrong_intent',valid(15,keys,r,pair,tx+b'!',z),False)
            check('wrong_root',valid(15,keys,bytes(32),pair,tx,z),False)
            check('wrong_policy',valid(1,keys,r,pair,tx,z),False)
            check('spent',valid(15,keys,r,pair,tx,z,False),False)
            check('missing_signature',valid(15,keys,r,pair,tx,z[:1]),False)
            check('wrong_path',valid(15,keys,r,(pair[0]^1,pair[1]),tx,z),False)
            check('changed_signature',valid(15,keys,r,pair,tx,(bytes([z[0][0]^1])+z[0][1:],z[1])),False)
            check('changed_opening',valid(15,keys[::-1],r,pair,tx,z),False)
        # Genuine signatures alone must not override a disallowed path.
        r=root(1,keys);pair=PAIRS[1];z=tuple(sign(i,intent(r,pair,tx)) for i in pair)
        check('disallowed_pair',valid(1,keys,r,pair,tx,z),False)
    return dict(python=sys.version.split()[0],openssl=req('openssl','version').decode().strip(),gcc=req('gcc','-dumpfullversion').decode().strip(),scope='offline bounded policy semantics and lab signatures',checks=counts,total=sum(counts.values()),mismatches=0)
if __name__=='__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
