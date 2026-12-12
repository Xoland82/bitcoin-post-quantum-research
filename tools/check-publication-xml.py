"""Read-only publication checks; no network or research-code execution."""
import json
import re
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from xml.etree import ElementTree as ET

SITE = "https://xoland82.github.io/bitcoin-post-quantum-research/"
SM = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
AT = "{http://www.w3.org/2005/Atom}"
PAGES = ("docs/index.html", "docs/de/index.html", "docs/research/index.html",
         "docs/research/authorization-freshness.html",
         "docs/research/authorization-history.html")

def url(p):
    rel = p.removeprefix("docs/")
    return SITE + rel.removesuffix("index.html") if rel.endswith("index.html") else SITE + rel

class Page(HTMLParser):
    def __init__(self, value):
        super().__init__()
        self.ids, self.links, self.canon, self.bad = [], [], [], []
        self.lang = None
        self.main = self.h1 = 0
        self.main_target = False
        self.feed(value)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a: self.ids.append(a["id"])
        if tag == "html": self.lang = a.get("lang")
        if tag == "main":
            self.main += 1
            self.main_target = a.get("id") == "main-content" and a.get("tabindex") == "-1"
        if tag == "h1": self.h1 += 1
        if tag in {"script","iframe","form","object","embed","base"} or any(k.startswith("on") for k in a):
            self.bad.append(tag)
        for k in ("href","src"):
            if k in a: self.links.append(a[k])
        if tag == "link" and "canonical" in a.get("rel","").split():
            self.canon.append(a.get("href"))

def target(base, href):
    if not href or any(ord(c)<32 for c in href) or chr(92) in href:
        raise ValueError("invalid href")
    u = urlsplit(urljoin(base,href))
    if u.scheme != "https" or u.username or u.password:
        raise ValueError("unsafe URL")
    if u.netloc != urlsplit(SITE).netloc: return None
    if not u.path.startswith(urlsplit(SITE).path): raise ValueError("project escape")
    rel = unquote(u.path[len(urlsplit(SITE).path):])
    if any(p in {".",".."} for p in rel.split("/")) or chr(92) in rel:
        raise ValueError("unsafe path")
    path = "docs/" + rel
    return (path+"index.html" if path.endswith("/") else path, unquote(u.fragment))

def xml(s):
    if re.search(r"<!\s*(DOCTYPE|ENTITY)",s,re.I): raise ValueError("DTD/entity")
    return ET.fromstring(s)

def validate(files, paths):
    issues = []
    count = 0
    def ck(ok,label):
        nonlocal count
        count += 1
        if not ok: issues.append(label)
    parsed = {p:Page(files[p]) for p in PAGES if p in files}
    ck(set(parsed)==set(PAGES),"page coverage")
    for p,page in parsed.items():
        ck(page.lang==("de" if p==PAGES[1] else "en"),p+" lang")
        ck(len(page.ids)==len(set(page.ids)),p+" duplicate ID")
        ck(page.main==page.h1==1,p+" main/h1")
        ck(page.main_target and "#main-content" in page.links,p+" skip navigation")
        ck(page.canon==[url(p)],p+" canonical")
        ck(not page.bad,p+" active content")
        for href in page.links:
            try:
                dest=target(url(p),href)
                if dest:
                    q,frag=dest
                    ck(q in paths,p+" missing local target "+href)
                    if frag: ck(q in parsed and frag in parsed[q].ids,p+" missing fragment "+href)
            except ValueError as e: ck(False,p+" "+str(e))
    try:
        root=xml(files["docs/sitemap.xml"])
        ck(root.tag==SM+"urlset","sitemap root")
        loc=[x.text for x in root.findall(SM+"url/"+SM+"loc")]
        ck(len(loc)==len(set(loc)),"duplicate sitemap URL")
        ck(set(loc)=={url(p) for p in PAGES},"sitemap canonical coverage")
    except (ValueError,KeyError,ET.ParseError): ck(False,"sitemap XML")
    try:
        root=xml(files["docs/feed.xml"])
        ck(root.tag==AT+"feed","Atom root")
        ck(all(root.find(AT+x) is not None for x in ("id","title","updated","author")),"Atom feed fields")
        entries=root.findall(AT+"entry")
        ck(bool(entries),"Atom entries")
        ids=[]
        for e in entries:
            ck(all(e.findtext(AT+x) for x in ("id","title","updated")),"Atom entry fields")
            ids.append(e.findtext(AT+"id"))
            links=e.findall(AT+"link")
            ck(bool(links),"Atom links")
            for link in links:
                dest=target(SITE,link.attrib["href"])
                ck(dest is not None and dest[0] in paths,"Atom local target")
        ck(len(ids)==len(set(ids)),"Atom unique IDs")
    except (ValueError,KeyError,ET.ParseError): ck(False,"Atom XML")
    try:
        claims=json.loads(files["RESEARCH-EVIDENCE.json"])["claims"]
        ids=[r["id"] for r in claims]
        ck(len(ids)==len(set(ids)),"claim unique IDs")
        for r in claims:
            ck(r["path"] in paths and bool(re.fullmatch(r"[a-f0-9]{40}",r["revision"])),"claim path/revision")
    except (ValueError,KeyError,TypeError): ck(False,"claim JSON")
    return {"checks":count,"issues":issues}

class Controls(unittest.TestCase):
    def fixture(self):
        f={p:'<html lang="'+("de" if p==PAGES[1] else "en")+'"><link rel="canonical" href="'+url(p)+'"><a href="#main-content">Skip</a><main id="main-content" tabindex="-1"><h1 id="x">Title</h1><a href="#x">Link</a></main></html>' for p in PAGES}
        f["docs/sitemap.xml"]='<urlset xmlns="'+SM[1:-1]+'">'+"".join("<url><loc>"+url(p)+"</loc></url>" for p in PAGES)+"</urlset>"
        f["docs/feed.xml"]='<feed xmlns="'+AT[1:-1]+'"><id>x</id><title>f</title><updated>x</updated><author/><entry><id>one</id><title>x</title><updated>x</updated><link href="'+url(PAGES[3])+'"/></entry></feed>'
        f["RESEARCH-EVIDENCE.json"]=json.dumps({"claims":[{"id":"a","path":PAGES[0],"revision":"a"*40}]})
        return f
    def test_valid(self):
        f=self.fixture()
        self.assertEqual(validate(f,set(f))["issues"],[])
    def mutate(self,p,a,b,expected):
        f=self.fixture()
        self.assertIn(a,f[p])
        f[p]=f[p].replace(a,b,1)
        self.assertTrue(any(expected in x for x in validate(f,set(f))["issues"]))
    def test_skip(self): self.mutate(PAGES[0],'href="#main-content"','href="#x"',"skip navigation")
    def test_fragment(self): self.mutate(PAGES[0],"#x","#absent","missing fragment")
    def test_escape(self): self.mutate(PAGES[0],"#x","../../","project escape")
    def test_scheme(self): self.mutate(PAGES[0],"#x","javascript:void(0)","unsafe URL")
    def test_id(self): self.mutate(PAGES[0],'<h1 id="x">','<h1 id="main-content">',"duplicate ID")
    def test_active(self): self.mutate(PAGES[0],'<h1 id="x">','<h1 id="x" onclick="x()">',"active content")
    def test_canonical(self): self.mutate(PAGES[1],url(PAGES[1]),SITE,"canonical")
    def test_xml(self): self.mutate("docs/sitemap.xml","</urlset>","</wrong>","sitemap XML")
    def test_missing_sitemap_page(self): self.mutate("docs/sitemap.xml","<url><loc>"+url(PAGES[4])+"</loc></url>","","sitemap canonical coverage")
    def test_dtd(self): self.mutate("docs/feed.xml","<feed","<!DOCTYPE feed><feed","Atom XML")
    def test_claim(self): self.mutate("RESEARCH-EVIDENCE.json",PAGES[0],"absent","claim path/revision")

if __name__=="__main__":
    if "--self-test" in sys.argv:
        unittest.main(argv=[sys.argv[0]])
    else:
        root=Path(__file__).resolve().parents[1]
        paths={p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and not p.is_symlink() and ".git" not in p.relative_to(root).parts}
        names=(*PAGES,"docs/sitemap.xml","docs/feed.xml","RESEARCH-EVIDENCE.json")
        f={p:(root/p).read_text(encoding="utf-8") for p in names if p in paths}
        result=validate(f,paths)
        print(json.dumps(result,indent=2))
        sys.exit(bool(result["issues"]))
