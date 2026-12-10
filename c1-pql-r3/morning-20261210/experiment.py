"""Offline synthetic R3-04/05/06 checks. Run with path to pinned R2 check.py."""
import ast, collections, hashlib as H, importlib.util, itertools as I, json, pathlib, subprocess as S, sys, tempfile
assert __debug__
p = pathlib.Path(sys.argv[1])
assert H.sha256(p.read_bytes()).hexdigest() == 'b0b59ea14a47368e022880f8e82019761bf90936194ee28c26248b302f7f4cb2'
spec = importlib.util.spec_from_file_location('r2', p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
# Extract the exact nested acceptance function, replacing only its closure with globals.
node = next(n for n in ast.walk(ast.parse(p.read_text())) if isinstance(n, ast.FunctionDef) and n.name == 'valid')
counts = collections.Counter()
mode = sys.argv[2]
assert mode in ('04','05','06')
def ck(name, actual, expected):
    if actual != expected: raise AssertionError((name, actual, expected))
    counts[name] += 1
provider = S.check_output(['openssl','version'],text=True).strip()
if mode != '06':
 with tempfile.TemporaryDirectory() as d:
    q = pathlib.Path(d)
    def cmd(*args): return S.run(['openssl', *map(str,args)], capture_output=True, timeout=60)
    def req(*args):
        r = cmd(*args); r.check_returncode(); return r.stdout
    keys = []
    for i, alg in enumerate(m.ALGS):
        req('genpkey','-algorithm',alg,'-out',q/f'k{i}')
        k = req('pkey','-in',q/f'k{i}','-pubout','-outform','DER')
        ck('04_key_encoding',k.startswith(m.DER[i]) and len(k)==len(m.DER[i])+m.SIZES[i],True)
        keys.append(k[len(m.DER[i]):])
    keys = tuple(keys)
    def sign(i,msg):
        (q/'msg').write_bytes(msg)
        req('pkeyutl','-sign','-rawin','-inkey',q/f'k{i}','-in',q/'msg','-out',q/'sig')
        return (q/'sig').read_bytes()
    def verify(i,k,msg,z):
        if len(z)!=m.SIG[i]: return False
        (q/'msg').write_bytes(msg); (q/'pub').write_bytes(m.DER[i]+k); (q/'sig').write_bytes(z)
        r=cmd('pkeyutl','-verify','-rawin','-pubin','-keyform','DER','-inkey',q/'pub','-in',q/'msg','-sigfile',q/'sig')
        if r.returncode==1 and b'Verification Failure' in r.stdout+r.stderr: return False
        r.check_returncode(); return True
    env = dict(vars(m),verify=verify)
    exec(compile(ast.Module(body=[node],type_ignores=[]),str(p),'exec'),env)
    valid = env['valid']; tx=m.tx()
    def state(raw): return {(b'X'*32,0):(1000,m.root(raw))}
    for s in (range(int(sys.argv[3]),int(sys.argv[4])+1) if mode=='04' else ()):
        raw=m.encode(s,keys); r=m.root(raw)
        for j,pair in enumerate(m.PAIRS):
            msg=m.message(r,pair,tx); z=tuple(sign(i,msg) for i in pair)
            for i,sig in zip(pair,z): ck('04_component_valid',verify(i,keys[i],msg,sig),True)
            enabled=bool(s & (1<<j))
            ck('04_allowed' if enabled else '04_forbidden',valid(raw,pair,tx,z,state(raw)),enabled)
    raw=m.encode(15,keys); r=m.root(raw)
    for pair in (m.PAIRS if mode=='05' else ()):
        msg=m.message(r,pair,tx); z=tuple(sign(i,msg) for i in pair)
        ck('05_baseline',valid(raw,pair,tx,z,state(raw)),True)
        # Change only the target context and supply matching synthetic state where applicable.
        alt=m.encode(1<<m.PAIRS.index(pair),keys)
        swapped=list(keys); swapped[0],swapped[1]=swapped[1],swapped[0]; swapped[2],swapped[3]=swapped[3],swapped[2]
        key_alt=m.encode(15,tuple(swapped)); path_alt=(1-pair[0],5-pair[1])
        cases=[('policy',alt,pair,tx,z,1),('keys',key_alt,pair,tx,z,1),('path',raw,path_alt,tx,z,1),('epoch',raw,pair,m.tx(epoch=2),z,2),('network',raw,pair,m.tx(network=b'OTHERLAB'),z,1),('algorithm_order',raw,pair,tx,z[::-1],1)]
        for name,opening,edge,t,sigs,epoch in cases:
            ck('05_reject_'+name,valid(opening,edge,t,sigs,state(opening),epoch),False)
            # Independently inspect both component checks, even when integrated guard rejects.
            _,ks=m.parse(opening); target=m.message(m.root(opening),edge,t)
            for i,sig in zip(edge,sigs): ck('05_component_reject_'+name,verify(i,ks[i],target,sig),False)
    provider=req('version').decode().strip()
# R3-06: finite tree comparison with a separate structural oracle.
keys=tuple(bytes([i])*n for i,n in enumerate(m.SIZES))
def tag(t,b):
    v=H.sha256(t).digest(); return H.sha256(v+v+b).digest()
def tree(ls):
    if len(ls)==1: return ls[0]
    if len(ls)==2: return tag(b'PQL-R2/Branch',b''.join(sorted(ls)))
    left=tree(ls[:2]); right=tree(ls[2:]); return tree([left,right])
def shape(ls):
    if len(ls)==1: return ('L',ls[0])
    if len(ls)==2: return ('B',*sorted([shape(ls[:1]),shape(ls[1:])]))
    return ('B',*sorted([shape(ls[:2]),shape(ls[2:])]))
for s in (range(1,16) if mode=='06' else ()):
    raw=m.encode(s,keys)
    digest=H.sha384(b'PQL-R2/384\0'+raw).digest()+H.shake_256(b'PQL-R2/SHAKE\0'+raw).digest(48)
    leaves=[tag(b'PQL-R2/Leaf',digest+bytes(pair)) for pair in m.PAIRS]
    intended=[i for i in range(4) if s>>i&1]
    wanted=tree([leaves[i] for i in intended]); ck('06_root_reference',m.root(raw),wanted)
    universe=leaves+[tag(b'PQL-R2/Other',digest)]
    for n in range(1,5):
        for seq in I.product(range(5),repeat=n):
            actual=tree([universe[i] for i in seq])==wanted
            oracle=shape(seq)==shape(intended)
            ck('06_shape_equivalence',actual,oracle)
            if actual: counts['06_matching_tree_observations']+=1
    old_leaves=[tag(b'C1/Leaf',digest+bytes(m.PAIRS[i])) for i in intended]
    if len(old_leaves) in (1,2,4):
        old=old_leaves
        while len(old)>1: old=[tag(b'C1/Branch',b''.join(sorted(old[i:i+2]))) for i in range(0,len(old),2)]
        ck('06_prior_tag_difference',old[0]!=wanted,True)
    else: counts['06_prior_unsupported_size_observations']+=1
print(json.dumps(dict(python=sys.version.split()[0],openssl=provider,counts=dict(sorted(counts.items())),mismatches=0),indent=2))
