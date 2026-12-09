"""Offline C1 opening and signature fixture; no Bitcoin consensus or wallet use."""
import hashlib, json, subprocess, sys, tempfile
from pathlib import Path
from itertools import product

PATHS = tuple(product((0,1),(2,3)))
SIZES = (1952,1952,48,48)
SIG = (3309,3309,16224,16224)
ALGS = ('ML-DSA-65',)*2 + ('SLH-DSA-SHA2-192s',)*2
DER = tuple(bytes.fromhex(x) for x in ('308207b2300b0609608648016503040312038207a100',)*2 + ('3040300b0609608648016503040316033100',)*2)
PREFIX = b'BTC-PQ-C0\x01'

def encode(keys):
    return PREFIX+b'\x03'+b''.join(bytes([i,1+i//2])+n.to_bytes(2,'big')+k for i,(n,k) in enumerate(zip(SIZES,keys)))

def parse(raw):
    if len(raw)!=4027 or raw[:11]!=PREFIX+b'\x03': raise ValueError('record')
    p=11; keys=[]
    for i,n in enumerate(SIZES):
        if raw[p:p+4]!=bytes([i,1+i//2])+n.to_bytes(2,'big'): raise ValueError('header')
        keys.append(raw[p+4:p+4+n]); p+=4+n
    if keys[0]==keys[1] or keys[2]==keys[3]: raise ValueError('duplicate')
    return tuple(keys)

def tagged(tag,data):
    t=hashlib.sha256(tag).digest()
    return hashlib.sha256(t+t+data).digest()

def root(raw):
    parse(raw)
    d=hashlib.sha384(b'C0-policy/SHA384\x00'+raw).digest()+hashlib.shake_256(b'C0-policy/SHAKE256\x00'+raw).digest(48)
    ls=[tagged(b'C1/Leaf',d+bytes(p)) for p in PATHS]
    while len(ls)>1:
        ls=[tagged(b'C1/Branch',b''.join(sorted((a,b)))) for a,b in zip(ls[::2],ls[1::2])]
    return ls[0]

def msg(ref,path,intent):
    return b'C1-LAB\x01'+ref+bytes(path)+len(intent).to_bytes(2,'big')+intent

def run():
    counts={}
    def check(name,a,b):
        assert a==b, name
        counts[name]=counts.get(name,0)+1
    def cmd(*args):
        return subprocess.run(['openssl',*map(str,args)],capture_output=True,timeout=60)
    def req(*args):
        p=cmd(*args); p.check_returncode(); return p.stdout
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp); keys=[]
        for i,alg in enumerate(ALGS):
            req('genpkey','-algorithm',alg,'-out',d/f'k{i}')
            der=req('pkey','-in',d/f'k{i}','-pubout','-outform','DER')
            assert der.startswith(DER[i]) and len(der)==len(DER[i])+SIZES[i]
            keys.append(der[len(DER[i]):])
        raw=encode(keys); ref=root(raw)
        check('opening_roundtrip',parse(raw),tuple(keys))
        def sign(i,m):
            (d/'m').write_bytes(m)
            req('pkeyutl','-sign','-rawin','-inkey',d/f'k{i}','-in',d/'m','-out',d/'s')
            return (d/'s').read_bytes()
        def valid(opening,reference,path,intent,sigs):
            if path not in PATHS or len(intent)>64 or len(sigs)!=2: return False
            try:
                ks=parse(opening)
                if root(opening)!=reference: return False
            except ValueError: return False
            (d/'m').write_bytes(msg(reference,path,intent))
            for i,s in zip(path,sigs):
                if len(s)!=SIG[i]: return False
                (d/'p').write_bytes(DER[i]+ks[i]); (d/'s').write_bytes(s)
                p=cmd('pkeyutl','-verify','-rawin','-pubin','-keyform','DER','-inkey',d/'p','-in',d/'m','-sigfile',d/'s')
                if p.returncode==1 and b'Verification Failure' in p.stdout+p.stderr: return False
                p.check_returncode()
            return True
        for path in PATHS:
            intent=b'approved fixture'; sigs=tuple(sign(i,msg(ref,path,intent)) for i in path)
            check('valid_pair',valid(raw,ref,path,intent,sigs),True)
            check('changed_intent',valid(raw,ref,path,b'other fixture',sigs),False)
            check('changed_root',valid(raw,bytes(32),path,intent,sigs),False)
            check('changed_opening',valid(raw[:-1]+bytes([raw[-1]^1]),ref,path,intent,sigs),False)
            check('missing_signature',valid(raw,ref,path,intent,sigs[:1]),False)
            check('swapped_signatures',valid(raw,ref,path,intent,sigs[::-1]),False)
            check('other_path',valid(raw,ref,(path[0]^1,path[1]),intent,sigs),False)
        for n in range(len(raw)):
            try: parse(raw[:n])
            except ValueError: check('truncated_opening',False,False)
            else: raise AssertionError('truncated opening accepted')
    return dict(python=sys.version.split()[0],openssl=req('version').decode().strip(),scope='offline C1 opening and signature fixture; trusted synthetic root',checks=counts,total=sum(counts.values()),mismatches=0)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
