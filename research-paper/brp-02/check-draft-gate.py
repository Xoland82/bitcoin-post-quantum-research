#!/usr/bin/env python3
"""Verify draft rights gate and stored CI evidence. Cannot authorize release."""
import copy, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
def read(p):
    def pairs(xs):
        d={}
        for k,v in xs:
            if k in d: raise ValueError("duplicate key")
            d[k]=v
        return d
    return json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=pairs)
def check(inv, ev, gate, zenodo):
    errors=[]
    def req(x,m):
        if not x: errors.append(m)
    result=ev["result"]
    entries=inv["entries"]
    paths=[e["path"] for e in entries]
    req(inv["baseline"]==result["baseline"] and inv["tree"]==result["tree"],"baseline mismatch")
    req(len(paths)==len(set(paths))==inv["files"]==result["files"],"inventory coverage")
    req(set(paths)==set(result["file_sha256"]),"hash coverage")
    req(all(re.fullmatch(r"[a-f0-9]{64}",str(e.get("sha256",""))) and e.get("sha256")==result["file_sha256"].get(e["path"]) for e in entries),"hash mismatch")
    req(all(e.get("rights_status")=="UNVERIFIED" and e.get("license_granted") is False and e.get("rights_evidence") is None for e in entries),"unauthorized rights promotion")
    req(inv.get("release_authorized") is False and inv.get("license_approved") is False,"inventory authorization")
    req(result.get("rights_cleared")==0 and result.get("release_authorized") is False,"evidence authorization")
    req(gate.get("release_authorized") is False and gate.get("license_approved") is False and gate.get("status")=="PENDING_RIGHTS_AND_RELEASE_REVIEW","release gate")
    req(all(gate.get(k) is None for k in ("approved_license","approved_commit","approved_tag","doi")),"unverified approval")
    req("license" not in zenodo,"unapproved Zenodo license")
    req(not any((ROOT/p).exists() for p in ("LICENSE","LICENSE.md","LICENSE.txt","COPYING","LICENSES")),"unexpected root license")
    req(any(e["path"]=="experiments/round03/check.py" and e.get("archive_disposition")=="HOLD_PRIVATE_ORIGIN_REVIEW" for e in entries),"private-origin hold absent")
    return errors
def main():
    a=[read(HERE/"RIGHTS-INVENTORY.json"),read(HERE/"SNAPSHOT-VERIFICATION-RESULT.json"),read(ROOT/"PUBLICATION-RELEASE-GATE.json"),read(ROOT/".zenodo.json")]
    err=check(*a)
    if err: raise SystemExit("FAIL: "+", ".join(err))
    controls=[
        (0,lambda x:x["entries"][0].update(sha256="0"*64)),
        (0,lambda x:x["entries"][0].update(rights_status="CLEARED")),
        (0,lambda x:x["entries"][0].update(license_granted=True)),
        (0,lambda x:x["entries"].pop()),
        (0,lambda x:x.update(release_authorized=True)),
        (1,lambda x:x["result"].update(rights_cleared=1)),
        (2,lambda x:x.update(release_authorized=True)),
        (2,lambda x:x.update(approved_commit="unverified")),
        (3,lambda x:x.update(license="MIT")),
        (0,lambda x:next(e for e in x["entries"] if e["path"]=="experiments/round03/check.py").update(archive_disposition="CANDIDATE_PENDING_REVIEW")),
    ]
    for j,(idx,mutate) in enumerate(controls):
        b=copy.deepcopy(a); mutate(b[idx])
        if not check(*b): raise SystemExit("negative control escaped: "+str(j))
    print(json.dumps({"draft_gate":"PASS_BLOCKED","negative_controls_passed":len(controls),"inventory_hash_bindings":len(a[0]["entries"]),"rights_cleared":0,"release_authorized":False}))
if __name__=="__main__": main()
