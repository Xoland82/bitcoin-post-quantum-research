#!/usr/bin/env python3
"""Read-only static source/provenance signals for the pinned public snapshot; not a legal or security clearance."""
import ast, json, re, subprocess, sys
from pathlib import Path
BASE="a6643817e7daf56a9bc28a5e495850b59a799aff"
def git(*args): return subprocess.check_output(["git",*args])
def scan(p,b):
    s=b.decode("utf-8",errors="strict")
    result={"path":p,"license_marker_count":len(re.findall(r"SPDX-License-Identifier|copyright|all rights reserved",s,re.I)),"origin_marker_count":len(re.findall(r"adapted from|copied from|derived from|private header|original local",s,re.I)),"external_url_count":len(re.findall(r"https?://[^\s<>]+",s)),"ai_attribution_marker_count":len(re.findall(r"AI.assist|ChatGPT|AI.generat",s,re.I))}
    if p.endswith(".py"):
        try:
            t=ast.parse(s)
            imports=set()
            for n in ast.walk(t):
                if isinstance(n,ast.Import): imports.update(a.name.split(".")[0] for a in n.names)
                elif isinstance(n,ast.ImportFrom) and n.module and n.level==0: imports.add(n.module.split(".")[0])
            result["python_import_roots"]=sorted(imports)
            result["non_stdlib_import_roots"]=sorted(imports-set(sys.stdlib_module_names))
        except SyntaxError: result["python_parse_error"]=True
    if p.endswith(".c"):
        result["c_include_count"]=len(re.findall(r"^\s*#\s*include\s*[<\"]",s,re.M))
    if p.endswith((".js",".cjs")):
        result["js_dependency_marker_count"]=len(re.findall(r"\brequire\s*\(|\bimport\s",s))
    return result
def main():
    inv=json.loads((Path(__file__).parent/"RIGHTS-INVENTORY.json").read_text())
    assert inv["baseline"]==BASE and inv["files"]==171
    control=scan("synthetic.py",b"# SPDX-License-Identifier: MIT\n# adapted from https://example.invalid\nimport json, example_external\n")
    assert control["license_marker_count"]==1 and control["origin_marker_count"]==1 and control["external_url_count"]==1 and control["non_stdlib_import_roots"]==["example_external"]
    rows=[scan(e["path"],git("cat-file","blob",e["git_blob"])) for e in inv["entries"]]
    result={"baseline":BASE,"files_scanned":len(rows),"python_files":sum("python_import_roots" in r or r.get("python_parse_error",False) for r in rows),"python_parse_error_paths":[r["path"] for r in rows if r.get("python_parse_error")],"python_non_stdlib_imports":{r["path"]:r["non_stdlib_import_roots"] for r in rows if r.get("non_stdlib_import_roots")},"marker_paths":{k:[r["path"] for r in rows if r[k]>0] for k in ("license_marker_count","origin_marker_count","external_url_count","ai_attribution_marker_count")},"synthetic_control":"PASS","rights_cleared":0,"release_authorized":False,"limits":"Markers are not proof of copyright, copying, dependency safety, or absence; no research execution, no private repo comparison."}
    print(json.dumps(result,sort_keys=True,indent=2))
if __name__=="__main__": main()
