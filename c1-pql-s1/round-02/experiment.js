"use strict";
function experiment(){
 const contexts=["A","B"],versions=[0,1],scopes=["X","Y"],requests=[0,1];
 const states=contexts.flatMap(context=>versions.flatMap(version=>scopes.map(scope=>({context,version,scope}))));
 const tuples=states.flatMap(s=>requests.map(request=>({...s,request})));
 const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
 function shape(o,full){
  const keys=full?["context","version","scope","request"]:["context","version","scope"];
  return o!==null&&typeof o==="object"&&!Array.isArray(o)&&Object.keys(o).length===keys.length&&keys.every(k=>own(o,k))&&contexts.includes(o.context)&&versions.includes(o.version)&&scopes.includes(o.scope)&&(!full||requests.includes(o.request));
 }
 function candidate(view,grant,query,verifier,mut="none"){
  if(!Array.isArray(view)||!view.every(x=>shape(x,false))||!shape(grant,true)||!shape(query,true))return false;
  if(verifier!==true&&mut!=="ignore-verifier")return false;
  const matches=view.filter(s=>s.context===query.context);
  if(matches.length!==1&&!(mut==="first-match"&&matches.length>0))return false;
  const current=matches[0];
  if(current.version!==query.version&&mut!=="ignore-current-version")return false;
  if(current.scope!==query.scope&&mut!=="ignore-current-scope")return false;
  return ["context","version","scope","request"].every(k=>mut!=="ignore-grant-"+k?grant[k]===query[k]:true);
 }
 // Independent finite relation construction: generate permitted queries from a
 // unique trusted current record and the grant tuple, rather than candidate output.
 function relation(view,grant,verified){
  const accepted=new Set();
  if(verified!==true||!Array.isArray(view)||!view.every(x=>shape(x,false))||!shape(grant,true))return accepted;
  for(const s of states){
   const matching=view.filter(x=>x.context===s.context);
   if(matching.length!==1||matching[0].version!==s.version||matching[0].scope!==s.scope)continue;
   for(const request of requests){
    const row={...s,request};
    if(JSON.stringify([row.context,row.version,row.scope,row.request])===JSON.stringify([grant.context,grant.version,grant.scope,grant.request]))accepted.add(JSON.stringify([row.context,row.version,row.scope,row.request]));
   }
  }
  return accepted;
 }
 const views=[[],...states.map(s=>[s]),...states.filter(s=>s.context==="A").flatMap(a=>states.filter(s=>s.context==="B").map(b=>[a,b])),...states.flatMap(s=>states.filter(t=>t.context===s.context).map(t=>[s,t]))];
 const mutants=["ignore-verifier","first-match","ignore-current-version","ignore-current-scope","ignore-grant-context","ignore-grant-version","ignore-grant-scope","ignore-grant-request"];
 let comparisons=0,accepted=0,mismatches=0;
 const disagreements=Object.fromEntries(mutants.map(m=>[m,0])),first={};
 for(const view of views)for(const grant of tuples)for(const verified of [false,true]){
  const expected=relation(view,grant,verified);
  for(const query of tuples){
   const oracle=expected.has(JSON.stringify([query.context,query.version,query.scope,query.request]));
   const actual=candidate(view,grant,query,verified);
   comparisons++;accepted+=Number(actual);mismatches+=Number(actual!==oracle);
   for(const mutant of mutants){if(candidate(view,grant,query,verified,mutant)!==oracle){disagreements[mutant]++;if(!first[mutant])first[mutant]={view,grant,query,verified,expected:oracle};}}
  }
 }
 const state=states[0],good=tuples[0];
 const malformed=[
  ["missing-query", [state],good,null,true],
  ["string-version", [state],good,{...good,version:"0"},true],
  ["unknown-context", [state],good,{...good,context:"C"},true],
  ["unknown-scope", [state],good,{...good,scope:"Z"},true],
  ["extra-field", [state],good,{...good,extra:true},true],
  ["array-query", [state],good,["A",0,"X",0],true],
  ["missing-request", [state],good,{context:"A",version:0,scope:"X"},true],
  ["missing-grant", [state],null,good,true],
  ["invalid-view", null,good,good,true],
  ["malformed-view", [{...state,version:"0"}],good,good,true],
  ["unknown-verifier", [state],good,good,undefined],
  ["truthy-verifier", [state],good,good,"true"],
  ["duplicate-current", [state,state],good,good,true],
  ["conflicting-current", [state,{...state,version:1}],good,good,true]
 ];
 const malformedResults=malformed.map(([label,view,grant,query,verified])=>({label,accepted:candidate(view,grant,query,verified)}));
 return {trustedViewCases:views.length,grantTuples:tuples.length,queryTuples:tuples.length,verifierStates:2,comparisons,accepted,rejected:comparisons-accepted,mismatches,malformedResults,mutantDisagreements:disagreements,firstCounterexamples:first};
}
const result=experiment();
console.log(JSON.stringify(result,null,2));
if(result.mismatches!==0||result.malformedResults.some(x=>x.accepted)||Object.values(result.mutantDisagreements).some(n=>n===0))process.exitCode=1;
