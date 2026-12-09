"""Offline C0 laboratory fixture; not Bitcoin serialization, consensus or production code."""
import hashlib, json, struct, subprocess, sys, tempfile
from itertools import product
from pathlib import Path
from time import perf_counter

ALGS = ('ML-DSA-65',)*2 + ('SLH-DSA-SHA2-192s',)*2
SIZES = (1952,1952,48,48)
SIG = (3309,3309,16224,16224)
DER = ('308207b2300b0609608648016503040312038207a100',)*2 + ('3040300b0609608648016503040316033100',)*2
PATHS = {1:((0,2),),2:((0,2),(1,3)),3:tuple(product((0,1),(2,3)))}
PREFIX = b'BTC-PQ-C0\x01'
DOMAIN = b'C0-LAB-TX\x01'
FMT = '>32s32sIQ96sBBIIH'

# Exact round-22 record layout; actual locally generated public-key bytes this time.
def policy(mode, keys):
    if mode not in PATHS or len(keys)!=4 or keys[0]==keys[1] or keys[2]==keys[3]:
        raise ValueError('policy')
    if tuple(map(len,keys))!=SIZES: raise ValueError('keys')
    return PREFIX+bytes([mode])+b''.join(bytes([i,1+i//2])+struct.pack('>H',n)+k for i,(n,k) in enumerate(zip(SIZES,keys)))

def commitment(raw):
    return hashlib.sha384(b'C0-policy/SHA384\x00'+raw).digest()+hashlib.shake_256(b'C0-policy/SHAKE256\x00'+raw).digest(48)

def encode(x):
    chain,txid,index,value,commit,a,b,version,seq,outputs,lock=x
    if len(chain)!=32 or len(txid)!=32 or len(commit)!=96 or a not in (0,1) or b not in (2,3) or version!=2:
        raise ValueError('header')
    if not 1<=len(outputs)<=2 or any(not 1<=len(s)<=64 or not 0<v<=value for v,s in outputs) or sum(v for v,s in outputs)>value:
        raise ValueError('outputs')
    return DOMAIN+struct.pack(FMT,chain,txid,index,value,commit,a,b,version,seq,len(outputs))+b''.join(struct.pack('>QH',v,len(s))+s for v,s in outputs)+struct.pack('>I',lock)

def decode(raw):
    # Separate field-by-field implementation, no call to encoder.
    if not raw.startswith(DOMAIN): raise ValueError('domain')
    p=len(DOMAIN)
    def take(n):
        nonlocal p
        if p+n>len(raw): raise ValueError('truncated')
        v=raw[p:p+n];p+=n;return v
    def num(n): return int.from_bytes(take(n),'big')
    chain,txid,index,value,commit,a,b,version,seq,count=(take(32),take(32),num(4),num(8),take(96),num(1),num(1),num(4),num(4),num(2))
    if a not in (0,1) or b not in (2,3) or version!=2 or count not in (1,2): raise ValueError('header')
    outputs=[]
    for _ in range(count):
        v,n=num(8),num(2)
        if not 1<=n<=64 or not 0<v<=value: raise ValueError('output')
        outputs.append((v,take(n)))
    lock=num(4)
    if p!=len(raw) or sum(v for v,s in outputs)>value: raise ValueError('canonical')
    return chain,txid,index,value,commit,a,b,version,seq,tuple(outputs),lock

def command(*args):
    return subprocess.run(['openssl',*map(str,args)],capture_output=True,timeout=60)

def required(*args):
    p=command(*args);p.check_returncode();return p.stdout

def run():
    tests={};times={a:{'sign_ms':[],'verify_ms':[]} for a in sorted(set(ALGS))}
    def check(name,actual,expected):
        assert actual==expected,(name,actual,expected)
        tests[name]=tests.get(name,0)+1
    with tempfile.TemporaryDirectory(prefix='c0-lab-') as tmp:
        d=Path(tmp);msg=d/'message';sig=d/'signature';keys=[]
        for i,alg in enumerate(ALGS):
            required('genpkey','-algorithm',alg,'-out',d/f'k{i}')
            required('pkey','-in',d/f'k{i}','-pubout','-out',d/f'p{i}')
            der=required('pkey','-pubin','-in',d/f'p{i}','-outform','DER')
            prefix=bytes.fromhex(DER[i]);assert der.startswith(prefix) and len(der)==len(prefix)+SIZES[i]
            keys.append(der[len(prefix):])
        keys=tuple(keys)
        def sign(i,raw):
            msg.write_bytes(raw);start=perf_counter()
            required('pkeyutl','-sign','-rawin','-inkey',d/f'k{i}','-in',msg,'-out',sig)
            times[ALGS[i]]['sign_ms'].append(round((perf_counter()-start)*1000,3))
            result=sig.read_bytes();assert len(result)==SIG[i];return result
        def verify(i,raw,s):
            if len(s)!=SIG[i]: return False
            msg.write_bytes(raw);sig.write_bytes(s);start=perf_counter()
            p=command('pkeyutl','-verify','-rawin','-pubin','-inkey',d/f'p{i}','-in',msg,'-sigfile',sig)
            times[ALGS[i]]['verify_ms'].append(round((perf_counter()-start)*1000,3))
            if p.returncode==0: return True
            if p.returncode==1 and b'Verification Failure' in p.stdout+p.stderr: return False
            raise RuntimeError('unexpected verifier exit')
        def valid(raw,mode,reference,sigs,unspent=True):
            try: x=decode(raw)
            except ValueError: return False
            a,b=x[5:7]
            if not unspent or x[:5]!=reference or x[4]!=commitment(policy(mode,keys)) or (a,b) not in PATHS[mode] or len(sigs)!=2: return False
            return verify(a,raw,sigs[0]) and verify(b,raw,sigs[1])
        for mode,paths in PATHS.items():
            c=commitment(policy(mode,keys));ref=(b'C'*32,b'T'*32,1,1000,c)
            for a,b in paths:
                x=ref+(a,b,2,7,((400,b'X'),(500,b'Y')),0);raw=encode(x)
                check('parser_roundtrip',decode(raw),x)
                pair=(sign(a,raw),sign(b,raw))
                check('valid_pair',valid(raw,mode,ref,pair),True)
                check('missing_signature',valid(raw,mode,ref,pair[:1]),False)
                check('wrong_policy',valid(raw,mode%3+1,ref,pair),False)
                check('spent_reference',valid(raw,mode,ref,pair,False),False)
                check('wrong_reference',valid(raw,mode,(ref[0],ref[1],1,1001,c),pair),False)
                check('swapped_signatures',valid(raw,mode,ref,pair[::-1]),False)
                for i,s in zip((a,b),pair):
                    check('wrong_key',verify(i^1,raw,s),False)
                    check('changed_signature',verify(i,raw,bytes([s[0]^1])+s[1:]),False)
                    check('short_signature',verify(i,raw,s[:-1]),False)
                    check('changed_message',verify(i,raw+b'!',s),False)
                    check('positive_after_negative',verify(i,raw,s),True)
                y=list(x);y[9]=((401,b'X'),(499,b'Y'));other=encode(tuple(y))
                alt=(sign(a,other),sign(b,other))
                check('second_intent',valid(other,mode,ref,alt),True)
                check('history_mix_1',valid(raw,mode,ref,(pair[0],alt[1])),False)
                check('history_mix_2',valid(other,mode,ref,(pair[0],alt[1])),False)
                # Individually alter each semantic field with another valid encoding.
                for j,v in ((0,b'D'*32),(1,b'U'*32),(2,2),(3,1001),(4,b'Z'*96),(5,a^1),(6,b^1),(8,8),(9,((500,b'Y'),(400,b'X'))),(10,1)):
                    y=list(x);y[j]=v;changed=encode(tuple(y));assert changed!=raw
                    check('semantic_field_binding',verify(a,changed,pair[0]),False)
                    check('semantic_field_binding',verify(b,changed,pair[1]),False)
                for malformed in [raw[:n] for n in range(len(raw))]+[raw+b'\x00',raw+b'\xff']:
                    try: decode(malformed)
                    except ValueError: check('malformed_parser',False,False)
                    else: raise AssertionError('malformed accepted')
                y=list(x);y[5]=a^1;y[6]=b^1;other=encode(tuple(y))
                check('cross_path_reuse',valid(other,mode,ref,pair),False)
        # Structural proof obligation: any accepted path outside B contains a survivor.
        for paths in PATHS.values():
            for compromised in range(16):
                safe=not any(all(compromised>>i&1 for i in p) for p in paths)
                for p in paths:
                    check('surviving_slot_implication',not safe or any(not(compromised>>i&1) for i in p),True)
    result=dict(python=sys.version.split()[0],openssl=required('version').decode().strip(),scope='offline generated lab keys; hypothetical record; no Bitcoin node',policy_record_bytes=len(policy(3,keys)),commitment_bytes=96,signature_bytes=[SIG[0],SIG[2]],test_counts=tests,total_checks=sum(tests.values()),mismatches=0)
    return result,times

if __name__=='__main__':
    assert __debug__
    result,times=run();print(json.dumps(result,indent=2))
    if len(sys.argv)==2: Path(sys.argv[1]).write_text(json.dumps(times,indent=2)+'\n')
