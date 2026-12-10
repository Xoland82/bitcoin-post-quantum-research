#!/usr/bin/env python3
"""Read-only targeted metadata consistency and pre-release gate. No external dependencies.
Not a full CFF/Zenodo schema validator or enforcement of manual GitHub releases."""
import argparse
import copy
import hashlib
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


# The preparation-state record is not a rights registry or a release authority.
PREFLIGHT = "research-paper/BRP-02-SHARED-LICENSING-PREFLIGHT-20261210.json"
EXPECTED_BLOCKERS = {
    "RIGHTS_CHAIN": "UNVERIFIED",
    "PROVIDER_HISTORICAL_TERMS": "UNVERIFIED",
    "PATENT_FTO_EXPORT_PRIVACY": "NOT_CLEARED",
    "JURISDICTION_SPECIFIC_LEGAL_REVIEW": "PARTIAL_SCREENING",
    "EXACT_LICENSE_FOUNDER_APPROVAL": "PENDING",
    "QUALIFIED_TIMESTAMP": "NOT_OBSERVED",
    "FORMAL_RELEASE_DOI": "BLOCKED_PENDING_RIGHTS_AND_RELEASE_REVIEW",
}
REQUIRED_SOURCES = {"DE-URHG", "DE-ZPO", "DE-ZPO-E", "EU-EIDAS", "EU-AIA",
                    "EU-OMNIBUS", "EU-AIA-2", "EU-AIA-50", "MIT", "CCBY",
                    "APACHE", "OAI-EU", "ANT-CONSUMER"}

def inspect_preflight(p):
    errors = []
    def require(ok, label):
        if not ok:
            errors.append(label)
    try:
        require(type(p["schema"]) is int and p["schema"] == 1, "preflight schema")
        require(p["status"] == "PROPOSED_NOT_GRANTED", "preflight status")
        require(all(p.get(k) is False for k in ("actual_grant", "license_approved", "release_authorized")),
                "preflight premature grant or approval")
        require(isinstance(p["baseline"], str) and bool(re.fullmatch(r"[a-f0-9]{40}", p["baseline"])),
                "preflight baseline format")
        beneficiaries = p["named_intended_beneficiaries"]
        require(isinstance(beneficiaries, list) and len(beneficiaries) == 2
                and set(beneficiaries) == {"OpenAI", "Anthropic"}, "preflight intended beneficiaries")
        model = p["recommended_model"]
        require(model["software_candidate"] == "MIT" and model["text_data_candidate"] == "CC-BY-4.0"
                and model["type"] == "parallel non-exclusive public standard licenses",
                "preflight candidate scope")
        gates = p["gates"]
        require(isinstance(gates, list) and len(gates) == len(EXPECTED_BLOCKERS)
                and {x["id"]: x["state"] for x in gates} == EXPECTED_BLOCKERS,
                "preflight missing, duplicate or changed blocker")
        sources = p["source_records"]
        ids = [x["id"] for x in sources]
        require(isinstance(sources, list) and len(ids) == len(set(ids)) and REQUIRED_SOURCES.issubset(ids),
                "preflight source anchors")
        require(all(isinstance(x["url"], str) and bool(re.fullmatch(r"https://[^\s]+", x["url"]))
                    for x in sources), "preflight source URL format")
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        errors.append("invalid preflight: "+str(e))
    return errors

def preflight_controls(p):
    controls = [
        ("grant", lambda a: a.update(actual_grant=True)),
        ("approval", lambda a: a.update(license_approved=True)),
        ("release", lambda a: a.update(release_authorized=True)),
        ("integer false", lambda a: a.update(actual_grant=0)),
        ("status", lambda a: a.update(status="APPROVED")),
        ("baseline", lambda a: a.update(baseline="unverified")),
        ("beneficiary", lambda a: a.update(named_intended_beneficiaries=["OpenAI"])),
        ("duplicate beneficiary", lambda a: a.update(named_intended_beneficiaries=["OpenAI", "OpenAI"])),
        ("candidate", lambda a: a["recommended_model"].update(software_candidate="Apache-2.0")),
        ("missing gate", lambda a: a["gates"].pop()),
        ("duplicate gate", lambda a: a["gates"].__setitem__(1, copy.deepcopy(a["gates"][0]))),
        ("promoted gate", lambda a: a["gates"][0].update(state="CLEARED")),
        ("missing source", lambda a: a.update(source_records=[x for x in a["source_records"] if x["id"] != "MIT"])),
        ("duplicate source", lambda a: a["source_records"].append(copy.deepcopy(a["source_records"][0]))),
        ("source scheme", lambda a: a["source_records"][0].update(url="file:///tmp/source")),
        ("missing field", lambda a: a.pop("actual_grant")),
    ]
    for label, mutate in controls:
        a = copy.deepcopy(p)
        mutate(a)
        if not inspect_preflight(a):
            raise ValueError("preflight negative control escaped: "+label)
    return len(controls)



# This is a narrow historical version-bound grant, not repository-wide clearance.
SCOPED = "c1-pql-s1/round-01/LICENSE-SCOPE.json"
SCOPED_EXPECTED = {
    "c1-pql-s1/round-01/experiment.js": ("MIT", "a013750e225208ad81a9c34ce038cda94b3e8522564e9773ad84732b62a5dad8", 2667),
    "c1-pql-s1/round-01/README.md": ("CC-BY-4.0", "9bbed62ade5ad9e2c86d54f00052ae983ea02e955857af1d3a5bc225dde8fa35", 3084),
    "c1-pql-s1/round-01/result.json": ("CC-BY-4.0", "cb8a1e6a083be812bc8da8d1269e9a5e8e3a32dca89a7f148aac261fba035d61", 2562),
}
def inspect_scoped(s, g):
    errors = []
    try:
        if s.get("status") != "SCOPED_GRANT_PUBLISHED_RIGHTS_HELD_ONLY":
            errors.append("scoped grant status")
        if s.get("baseline") != "e494d96d7018dc32a4dd537f24383830b22db415" or s.get("repository_id") != 1490336910:
            errors.append("scoped baseline/repo")
        if g.get("scoped_license_manifest") != SCOPED:
            errors.append("scoped gate binding")
        if s.get("formal_release_authorized") is not False or s.get("repository_wide_license_approved") is not False:
            errors.append("scoped grant expansion")
        if s.get("human_editorial_review") != "NOT_OBSERVED" or s.get("independent_legal_review") != "NOT_OBSERVED":
            errors.append("unverified review promotion")
        items = s["entries"]
        actual = {x["path"]: (x["license"], x["sha256"], x["bytes"]) for x in items}
        if len(items) != len(SCOPED_EXPECTED) or actual != SCOPED_EXPECTED:
            errors.append("scoped manifest mismatch")
        if any(p.is_file() and p.name.lower().startswith(("license", "copying")) for p in ROOT.iterdir()):
            errors.append("unexpected root license")
        for path, (_, sha, size) in SCOPED_EXPECTED.items():
            raw = (ROOT/path).read_bytes()
            if len(raw) != size or hashlib.sha256(raw).hexdigest() != sha:
                errors.append("scoped file bytes changed: "+path)
        if not (ROOT/"c1-pql-s1/round-01/LICENSE-SCOPE.md").is_file() or not (ROOT/"c1-pql-s1/round-01/LICENSE-MIT.txt").is_file():
            errors.append("missing license notice")
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        errors.append("invalid scoped record: "+str(exc))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--release-ready", action="store_true")
    args = parser.parse_args()
    cff = (ROOT/"CITATION.cff").read_text(encoding="utf-8")
    z = strict_json((ROOT/".zenodo.json").read_text(encoding="utf-8"))
    g = strict_json((ROOT/"PUBLICATION-RELEASE-GATE.json").read_text(encoding="utf-8"))
    p = strict_json((ROOT/PREFLIGHT).read_text(encoding="utf-8"))
    s = strict_json((ROOT/SCOPED).read_text(encoding="utf-8"))
    errors = inspect(cff, z, g) + inspect_preflight(p) + inspect_scoped(s, g)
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
        print("shared licensing preflight controls: 1 positive, %d negative passed" % preflight_controls(p))
        for key in ("formal_release_authorized", "repository_wide_license_approved"):
            bad = copy.deepcopy(s)
            bad[key] = True
            if not inspect_scoped(bad, g):
                raise ValueError("scoped expansion control escaped: "+key)
        bad = copy.deepcopy(s)
        bad["entries"].append(copy.deepcopy(bad["entries"][0]))
        if not inspect_scoped(bad, g):
            raise ValueError("scoped duplicate control escaped")
        print("scoped grant: 3 exact file hashes matched; 3 negative controls passed")
    print(json.dumps({"metadata":"CONSISTENT_WITH_DRAFT","release":"BLOCKED_PENDING_RIGHTS_AND_RELEASE_REVIEW","doi":"NOT_ASSIGNED"}))
    # This preparation revision cannot authorize releases. A later reviewed
    # change must implement a gate for the actual approved commit/tag/license.
    return 2 if args.release_ready else 0

if __name__ == "__main__":
    sys.exit(main())
