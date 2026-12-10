#!/usr/bin/env python3
"""Read-only targeted metadata consistency and pre-release gate. No external dependencies.
Not a full CFF/Zenodo schema validator or enforcement of manual GitHub releases."""
import argparse
import copy
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
def strict_json(s):
    def pairs(items):
        d = {}
        for k, v in items:
            if k in d:
                raise ValueError("duplicate JSON key: " + k)
            d[k] = v
        return d
    return json.loads(s, object_pairs_hook=pairs)

def orcid_valid(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]", value):
        return False
    digits = value.replace("-", "")
    total = 0
    for d in digits[:-1]:
        total = (total + int(d)) * 2
    check = (12 - total % 11) % 11
    return digits[-1] == ("X" if check == 10 else str(check))

def fields(cff):
    # Restricted extraction of the current double-quoted scalars only.
    # Fail on missing or duplicate matching fields; not a general YAML parser.
    out = {}
    for key in ("title", "family-names", "given-names", "orcid", "abstract"):
        matches = re.findall(r"^\s*(?:-\s+)?"+key+r':\s*("(?:[^"\\]|\\.)*")\s*$', cff, re.M)
        if len(matches) != 1:
            raise ValueError("expected exactly one quoted CFF field: " + key)
        out[key] = json.loads(matches[0])
    out["keywords"] = re.findall(r"^  - ([^\n]+)$", cff.split("keywords:\n", 1)[1], re.M) if "keywords:\n" in cff else []
    return out

def inspect(cff, z, g):
    errors = []
    def require(ok, label):
        if not ok:
            errors.append(label)
    try:
        f = fields(cff)
        require(cff.startswith("cff-version: 1.2.0\n"), "CFF version")
        require(z.get("title") == f["title"], "title mismatch")
        require(z.get("upload_type") == "software", "resource type")
        require(z.get("keywords") == f["keywords"], "keywords mismatch")
        require(isinstance(z.get("description"), str) and z["description"].startswith(f["abstract"]), "scope mismatch")
        people = z.get("creators")
        require(isinstance(people, list) and len(people) == 1, "creator count requires attribution review")
        if isinstance(people, list) and len(people) == 1:
            p = people[0]
            require(p.get("name") == f["family-names"]+", "+f["given-names"], "creator mismatch")
            require(orcid_valid(p.get("orcid")), "ORCID checksum")
            require(f["orcid"] == "https://orcid.org/"+str(p.get("orcid")), "ORCID mismatch")
        require(g.get("schema_version") == 1, "gate version")
        require(not any(k in z for k in ("doi", "publication_date", "version")), "unverified publication identifier/date/version")
        require(g.get("status") == "PENDING_RIGHTS_AND_RELEASE_REVIEW", "gate status requires reviewed update")
        require(g.get("release_authorized") is False and g.get("license_approved") is False, "unauthorized release or license")
        require(all(g.get(k) is None for k in ("approved_license","approved_commit","approved_tag","doi")), "unverified approval or DOI")
        require("license" not in z, "license not approved")
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        errors.append("invalid metadata: "+str(e))
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--release-ready", action="store_true")
    args = parser.parse_args()
    cff = (ROOT/"CITATION.cff").read_text(encoding="utf-8")
    z = strict_json((ROOT/".zenodo.json").read_text(encoding="utf-8"))
    g = strict_json((ROOT/"PUBLICATION-RELEASE-GATE.json").read_text(encoding="utf-8"))
    errors = inspect(cff, z, g)
    if errors:
        print(json.dumps({"metadata":"FAIL","errors":errors}))
        return 1
    if args.self_test:
        controls = [
            ("title", lambda a,b: a.update(title="wrong")),
            ("creator", lambda a,b: a["creators"][0].update(name="wrong")),
            ("checksum", lambda a,b: a["creators"][0].update(orcid="0009-0004-7754-2252")),
            ("license", lambda a,b: a.update(license="cc-by-4.0")),
            ("doi", lambda a,b: a.update(doi="unverified")),
            ("release", lambda a,b: b.update(release_authorized=True)),
            ("gate", lambda a,b: b.update(approved_commit="unverified")),
            ("keywords", lambda a,b: a.update(keywords=[])),
        ]
        for label, mutate in controls:
            a, b = copy.deepcopy(z), copy.deepcopy(g)
            mutate(a,b)
            if not inspect(cff,a,b):
                print("negative control escaped: "+label)
                return 1
        try:
            strict_json('{"title":1,"title":2}')
        except ValueError:
            pass
        else:
            print("duplicate JSON key escaped")
            return 1
        print("metadata controls: 1 positive, 9 negative passed")
    print(json.dumps({"metadata":"CONSISTENT_WITH_DRAFT","release":"BLOCKED_PENDING_RIGHTS_AND_RELEASE_REVIEW","doi":"NOT_ASSIGNED"}))
    # This preparation revision cannot authorize releases. A later reviewed
    # change must implement a gate for the actual approved commit/tag/license.
    return 2 if args.release_ready else 0

if __name__ == "__main__":
    sys.exit(main())
