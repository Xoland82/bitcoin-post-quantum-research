"""Replay original research programs from a local checkout of the public tree."""
import hashlib,json,subprocess,sys
from pathlib import Path

def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def run(root):
    root=Path(root);rows=[]
    for i in (3,5,6,7,8,9,10,11,12,*range(13,23)):
        name=f'round{i:02d}';d=root/'experiments'/name if i<=12 else root/name
        s=(d/'check.py').read_bytes();r=(d/'result.json').read_bytes()
        p=subprocess.run([sys.executable,str(d/'check.py')],capture_output=True,timeout=120)
        rows.append(dict(round=i,source_sha256=sha(s),result_sha256=sha(r),source_blob=blob(s),result_blob=blob(r),exit_code=p.returncode,byte_identical=p.stdout==r))
    return dict(python=sys.version.split()[0],scope='local replay of historical public source and result pairs',runs=len(rows),byte_identical=sum(r['exit_code']==0 and r['byte_identical'] for r in rows),rows=rows)
if __name__=='__main__':
    print(json.dumps(run(sys.argv[1]),indent=2))
