// Offline, read-only static site and evidence-path checker. Node.js, no dependencies.
// Scope: selected HTML href/ID/active-element checks, sitemap paths, JSON claim paths and feed markers.
// Not a full HTML/XML/CFF validator, security audit or browser test.
"use strict";
const fs = require("node:fs"), path = require("node:path");
const root = path.resolve(__dirname, "..");
const files = {}, paths = new Set();
function walk(dir) {
 for (const e of fs.readdirSync(dir,{withFileTypes:true})) {
  if (e.name === ".git" || e.isSymbolicLink()) continue;
  const p=path.join(dir,e.name); if(e.isDirectory()) walk(p); else if(e.isFile()) paths.add(path.relative(root,p).split(path.sep).join("/"));
 }
}
walk(root);
for(const p of paths) if ((p.startsWith("docs/") && p.endsWith(".html") && !p.includes("google8390")) || ["docs/sitemap.xml","docs/feed.xml","RESEARCH-EVIDENCE.json"].includes(p)) files[p]=fs.readFileSync(path.join(root,p),"utf8");
const checkSite = function checkSite(files,paths){
 let n=0;const issues=[];const prefix="https://xoland82.github.io/bitcoin-post-quantum-research/";
 function ck(ok,label){n++;if(!ok)issues.push(label);}
 function resolve(path,href){let x=href.split("#")[0];if(x.startsWith(prefix))x="docs/"+x.slice(prefix.length);else if(/^[a-z]+:/i.test(x)||x.startsWith("//"))return null;else if(!x)return path;else x=path.slice(0,path.lastIndexOf("/")+1)+x;let z=[];for(let p of x.split("/")){if(p==="..")z.pop();else if(p&&p!==".")z.push(p);}return z.join("/")+(x.endsWith("/")?"/index.html":"");}
 for(const [p,s] of Object.entries(files)){if(!p.startsWith("docs/")||!p.endsWith(".html"))continue;let ids=[...s.matchAll(/\bid="([^"]+)"/g)].map(x=>x[1]);ck(new Set(ids).size===ids.length,p+": unique IDs");ck(!/<script\b|<iframe\b|<form\b/i.test(s),p+": no active elements");ck(/<html lang="(?:en|de)"/.test(s),p+": language");ck(/<title>[^<]+<\/title>/.test(s),p+": title");for(const v of s.matchAll(/\bhref="([^"]+)"/g)){let href=v[1];if(href.startsWith("#"))ck(ids.includes(href.slice(1)),p+":"+href);else{let dest=resolve(p,href);if(dest!==null)ck(paths.has(dest),p+":"+href+" => "+dest);}}}
 let urls=[...files["docs/sitemap.xml"].matchAll(/<loc>([^<]+)<\/loc>/g)].map(x=>x[1]);ck(urls.length===new Set(urls).size,"sitemap unique");for(const u of urls)ck(paths.has(resolve("docs/index.html",u)),"sitemap "+u);
 for(const x of JSON.parse(files["RESEARCH-EVIDENCE.json"]).claims)ck(paths.has(x.path),"claim "+x.id);
 ck(/<feed xmlns="http:\/\/www.w3.org\/2005\/Atom">/.test(files["docs/feed.xml"]),"feed namespace");ck(files["docs/feed.xml"].includes("</entry>")&&files["docs/feed.xml"].includes("</feed>"),"feed closing tags");
 return {checks:n,issues};
};
const result=checkSite(files,paths);
console.log(JSON.stringify(result,null,2));if(result.issues.length)process.exitCode=1;
