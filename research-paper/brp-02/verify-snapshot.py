#!/usr/bin/env python3
"""Read-only pinned public snapshot verification. No license grant or research execution."""
import argparse, hashlib, io, json, re, subprocess, tarfile
from pathlib import Path, PurePosixPath

BASE = "a6643817e7daf56a9bc28a5e495850b59a799aff"
TREE = "b3c956dbba84785b22df00925634bcf646eddc64"
def git(*args):
    return subprocess.check_output(["git", *args])
def sha(b): return hashlib.sha256(b).hexdigest()
def require(ok, label):
    if not ok: raise ValueError(label)
def manifests(blobs):
    count=0
    for p,b in blobs.items():
        if PurePosixPath(p).name != "SHA256SUMS": continue
        for line in b.decode("utf-8").splitlines():
            if not line.strip(): continue
            m=re.fullmatch(r"([0-9a-f]{64}) [ *](.+)",line)
            require(m is not None, "malformed historical manifest: "+p)
            rel=PurePosixPath(m.group(2))
            require(not rel.is_absolute() and ".." not in rel.parts,"unsafe manifest path: "+p)
            target=str(PurePosixPath(p).parent / rel)
            require(target in blobs,"missing manifest member: "+target)
            require(sha(blobs[target])==m.group(1),"historical hash mismatch: "+target)
            count+=1
    return count
def main():
    inv=json.loads((Path(__file__).parent/"RIGHTS-INVENTORY.json").read_text(encoding="utf-8"))
    require(inv["baseline"]==BASE and inv["tree"]==TREE,"inventory baseline mismatch")
    require(inv["release_authorized"] is False and inv["license_approved"] is False,"unexpected authority")
    require(git("rev-parse",BASE+"^{tree}").decode().strip()==TREE,"tree mismatch")
    rows={}
    blobs={}
    for raw in git("ls-tree","-r","-z",BASE).split(b"\0"):
        if not raw: continue
        metadata,path=raw.split(b"\t",1)
        mode,kind,oid=metadata.decode("ascii").split()
        p=path.decode("utf-8")
        require(kind=="blob" and mode=="100644","unexpected object type: "+p)
        require(p not in rows,"duplicate path")
        b=git("cat-file","blob",oid)
        actual=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
        require(actual==oid,"blob identity mismatch: "+p)
        rows[p]=(oid,len(b),mode)
        blobs[p]=b
    expected={e["path"]:(e["git_blob"],e["bytes"],e["mode"]) for e in inv["entries"]}
    require(len(expected)==len(inv["entries"])==inv["files"],"inventory count")
    require(rows==expected,"inventory/tree mismatch")
    require(all(e.get("sha256")==sha(blobs[e["path"]]) for e in inv["entries"]),"stored SHA-256 mismatch")
    require(sum(len(b) for b in blobs.values())==inv["bytes"],"byte count mismatch")
    require(all(e["rights_status"]=="UNVERIFIED" and e["license_granted"] is False for e in inv["entries"]),"unexpected rights claim")
    archive=git("archive","--format=tar",BASE)
    seen={}
    with tarfile.open(fileobj=io.BytesIO(archive),mode="r:") as tf:
        for member in tf:
            if member.isdir(): continue
            require(member.isfile() and member.name not in seen,"unexpected archive entry")
            require(member.name in blobs,"unexpected archive path")
            require(tf.extractfile(member).read()==blobs[member.name],"archive byte mismatch: "+member.name)
            seen[member.name]=True
    require(set(seen)==set(blobs),"archive path mismatch")
    patterns=[rb"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----",rb"gh[pousr]_[A-Za-z0-9]{30,}",rb"github_pat_[A-Za-z0-9_]{40,}",rb"AKIA[0-9A-Z]{16}",rb"sk-[A-Za-z0-9_-]{32,}"]
    hits=[p for p,b in blobs.items() if any(re.search(pat,b) for pat in patterns)]
    lfs=[p for p,b in blobs.items() if b.startswith(b"version https://git-lfs.github.com/spec/v1\n")]
    n=manifests(blobs)
    result={"baseline":BASE,"tree":TREE,"files":len(blobs),"bytes":sum(map(len,blobs.values())),"historical_manifests":sum(PurePosixPath(p).name=="SHA256SUMS" for p in blobs),"manifest_checks":n,"git_archive_tar_sha256":sha(archive),"archive_members_verified":len(seen),"limited_secret_marker_hit_paths":hits,"lfs_pointer_paths":lfs,"rights_cleared":0,"release_authorized":False,"file_sha256":{p:sha(b) for p,b in sorted(blobs.items())}}
    print(json.dumps(result,sort_keys=True,indent=2))
    if hits or lfs: return 2
    return 0
if __name__=="__main__": raise SystemExit(main())
