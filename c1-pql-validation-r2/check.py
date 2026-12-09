"""Offline synthetic C1-PQL refinement. Not a Bitcoin transaction format or node."""
import hashlib as h, itertools as it, json, struct, subprocess as sp, sys, tempfile
from pathlib import Path
from collections import Counter
PAIRS=tuple(it.product(range(2),range(2,4)))
ALGS=('ML-DSA-65',)*2+('SLH-DSA-SHA2-192s',)*2
SIZES=(1952,1952,48,48); SIG=(3309,3309,16224,16224)
DER=tuple(bytes.fromhex(x) for x in ('308207b2300b0609608648016503040312038207a100',)*2+('3040300b0609608648016503040316033100',)*2)
MAGIC=b'PQL-R2\x01'; NETWORK=b'LAB-ONLY'; CTX=b'PQL-R2/Intent\x00'
def tag(t,b):
    z=h.sha256(t).digest();return h.sha256(z+z+b).digest()
def encode(s,keys):
    if not 1<=s<=15 or len(keys)!=4 or tuple(map(len,keys))!=SIZES:raise ValueError('policy')
    return MAGIC+bytes([s])+b''.join(bytes([i,1+i//2])+struct.pack('>H',n)+k for i,(n,k) in enumerate(zip(SIZES,keys)))
def parse(raw):
    if len(raw)!=len(MAGIC)+1+sum(SIZES)+16 or not raw.startswith(MAGIC):raise ValueError('opening')
    s=raw[len(MAGIC)];p=len(MAGIC)+1;keys=[]
    if not 1<=s<=15:raise ValueError('selector')
    for i,n in enumerate(SIZES):
        if raw[p:p+4]!=bytes([i,1+i//2])+struct.pack('>H',n):raise ValueError('slot')
        keys.append(raw[p+4:p+4+n]);p+=4+n
    if keys[0]==keys[1] or keys[2]==keys[3]:raise ValueError('duplicate within family')
    return s,tuple(keys)
def root(raw):
    s,_=parse(raw)
    d=h.sha384(b'PQL-R2/384\x00'+raw).digest()+h.shake_256(b'PQL-R2/SHAKE\x00'+raw).digest(48)
    leaves=[tag(b'PQL-R2/Leaf',d+bytes(p)) for i,p in enumerate(PAIRS) if s>>i&1]
    while len(leaves)>1:
        leaves=[tag(b'PQL-R2/Branch',b''.join(sorted((leaves[i],leaves[i+1])))) if i+1<len(leaves) else leaves[i] for i in range(0,len(leaves),2)]
    return leaves[0]
def evaluate(s,v):return any(s>>i&1 and v>>a&1 and v>>b&1 for i,(a,b) in enumerate(PAIRS))
# Fixed synthetic record: one input/output, explicit network, version, epoch,
# outpoint, amount, sequence, destination, output amount and locktime. No wire format.
FMT=struct.Struct('>8sBI32sIQI32sQI')
def tx(epoch=1,txid=b'X'*32,index=0,amount=1000,seq=7,dest=b'D'*32,out=900,lock=0,network=NETWORK,version=1):return FMT.pack(network,version,epoch,txid,index,amount,seq,dest,out,lock)
def decode(t):
    if len(t)!=FMT.size:raise ValueError('size')
    net,v,e,tid,i,a,seq,d,o,l=FMT.unpack(t)
    if net!=NETWORK or v!=1 or not 0<o<=a<=10**12:raise ValueError('fields')
    return e,tid,i,a,seq,d,o,l
def message(r,p,t):return CTX+r+bytes(p)+t

def run():
    counts=Counter()
    def ck(n,x,y):
        if x!=y:raise AssertionError((n,x,y))
        counts[n]+=1
    for s in range(1,16):
        for v in range(16):
            oracle=any({a,b}<=set(i for i in range(4) if v>>i&1) for j,(a,b) in enumerate(PAIRS) if s>>j&1)
            ck('finite_policy',evaluate(s,v),oracle)
            ck('both_families',not evaluate(s,v) or bool(v&3 and v&12),True)
            ck('recovery_complement',evaluate(s,15^v),any(not(v>>a&1 or v>>b&1) for j,(a,b) in enumerate(PAIRS) if s>>j&1))
            for w in range(16):
                if v&w==v:ck('monotonicity',not evaluate(s,v) or evaluate(s,w),True)
    with tempfile.TemporaryDirectory() as td:
        p=Path(td);keys=[]
        def cmd(*a):return sp.run(['openssl',*map(str,a)],capture_output=True,timeout=60)
        def req(*a):r=cmd(*a);r.check_returncode();return r.stdout
        for i,alg in enumerate(ALGS):
            req('genpkey','-algorithm',alg,'-out',p/f'k{i}')
            k=req('pkey','-in',p/f'k{i}','-pubout','-outform','DER')
            ck('key_encoding',k.startswith(DER[i]) and len(k)==len(DER[i])+SIZES[i],True);keys.append(k[len(DER[i]):])
        keys=tuple(keys)
        def sign(i,m):
            (p/'m').write_bytes(m);req('pkeyutl','-sign','-rawin','-inkey',p/f'k{i}','-in',p/'m','-out',p/'s');return (p/'s').read_bytes()
        def verify(i,k,m,z):
            if len(z)!=SIG[i]:return False
            (p/'m').write_bytes(m);(p/'k').write_bytes(DER[i]+k);(p/'s').write_bytes(z)
            r=cmd('pkeyutl','-verify','-rawin','-pubin','-keyform','DER','-inkey',p/'k','-in',p/'m','-sigfile',p/'s')
            if r.returncode==1 and b'Verification Failure' in r.stdout+r.stderr:return False
            r.check_returncode();return True
        # State is a trusted synthetic mapping, not independently authenticated ledger data.
        def valid(raw,pair,t,z,state,current_epoch=1):
            try:s,ks=parse(raw); e,tid,i,a,*_=decode(t)
            except ValueError:return False
            if e!=current_epoch or pair not in PAIRS or not s>>PAIRS.index(pair)&1 or len(z)!=2:return False
            ref=state.get((tid,i))
            if ref is None or ref!=(a,root(raw)):return False
            return all(verify(i,ks[i],message(ref[1],pair,t),sig) for i,sig in zip(pair,z))
        roots={}
        for s in range(1,16):
            raw=encode(s,keys);ck('opening_roundtrip',parse(raw),(s,keys));roots[s]=root(raw)
            for t in range(1,16):
                if t<s:ck('distinct_policy_roots',roots[t]!=roots[s],True)
        raw=encode(15,keys);r=roots[15];t=tx();state={(b'X'*32,0):(1000,r)}
        for n in range(len(raw)):
            try:parse(raw[:n])
            except ValueError:ck('opening_prefix_rejection',True,True)
            else:raise AssertionError('prefix')
        for n in range(len(t)):
            try:decode(t[:n])
            except ValueError:ck('tx_prefix_rejection',True,True)
            else:raise AssertionError('prefix tx')
        for pair in PAIRS:
            z=tuple(sign(i,message(r,pair,t)) for i in pair)
            ck('positive',valid(raw,pair,t,z,state),True)
            for label,changed in [('destination',tx(dest=b'E'*32)),('output_amount',tx(out=899)),('sequence',tx(seq=8)),('locktime',tx(lock=1)),('epoch',tx(epoch=2)),('input_id',tx(txid=b'Y'*32)),('input_index',tx(index=1)),('input_amount',tx(amount=1001)),('network',tx(network=b'OTHERLAB')),('version',tx(version=2)),('overspend',tx(out=1001)),('trailing',t+b'!')]:
                ck('reject_'+label,valid(raw,pair,changed,z,state),False)
            ck('reject_spent',valid(raw,pair,t,z,{}),False)
            ck('reject_wrong_current_epoch',valid(raw,pair,t,z,state,2),False)
            ck('reject_wrong_state_root',valid(raw,pair,t,z,{(b'X'*32,0):(1000,bytes(32))}),False)
            ck('reject_wrong_policy',valid(encode(1,keys),pair,t,z,state),False)
            ck('reject_signature',valid(raw,pair,t,(bytes([z[0][0]^1])+z[0][1:],z[1]),state),False)
            ck('reject_missing_signature',valid(raw,pair,t,z[:1],state),False)
            ck('reject_opening',valid(raw[:-1]+bytes([raw[-1]^1]),pair,t,z,state),False)
        raw=encode(1,keys);r=roots[1];pair=PAIRS[1];state={(b'X'*32,0):(1000,r)}
        z=tuple(sign(i,message(r,pair,t)) for i in pair)
        for i,sig in zip(pair,z):ck('disallowed_pair_signature_valid_separately',verify(i,keys[i],message(r,pair,t),sig),True)
        ck('disallowed_pair_rejected',valid(raw,pair,t,z,state),False)
    return {'scope':'synthetic fixed record and trusted local mapping; no Bitcoin consensus','python':sys.version.split()[0],'openssl':req('version').decode().strip(),'counts':dict(counts),'total':sum(counts.values()),'mismatches':0,'opening_bytes':len(raw),'synthetic_transaction_bytes':FMT.size,'raw_signature_bytes':SIG[0]+SIG[2]}
if __name__=='__main__':print(json.dumps(run(),indent=2))
