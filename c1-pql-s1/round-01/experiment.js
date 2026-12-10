"use strict";
function experiment(){
 const alphabet=[{op:"grant",ctx:"A"},{op:"grant",ctx:"B"},...["A","B"].flatMap(ctx=>[0,1].flatMap(id=>[false,true].map(valid=>({op:"consume",ctx,id,valid}))))];
 const initial=()=>({A:{granted:false,used:null},B:{granted:false,used:null}});
 function candidate(s,a,mutant){
  const n=JSON.parse(JSON.stringify(s)), g=n[a.ctx];
  if(a.op==="grant"){if(!g.granted){g.granted=true;return [n,"GRANTED",0]}return [n,"ALREADY_GRANTED",0]}
  if(!a.valid&&mutant!=="ignore-invalid")return [n,"DENIED_INVALID",0];
  if(!g.granted&&mutant!=="ignore-grant")return [n,"DENIED_NO_GRANT",0];
  if(g.used!==null&&mutant!=="ignore-used"){
   if(g.used===a.id)return [n,"IDEMPOTENT_RETRY",mutant==="retry-effect"?1:0];
   return [n,"DENIED_CONSUMED",0];
  }
  g.used=a.id;return [n,"AUTHORIZED",1];
 }
 // Reference derives eligibility from prior admitted event sequence, not candidate state.
 function oracle(history,a){
  const events=history.filter(e=>e.a.ctx===a.ctx);
  const grant=events.some(e=>e.out==="GRANTED");
  const use=events.find(e=>e.out==="AUTHORIZED");
  if(a.op==="grant")return [grant?"ALREADY_GRANTED":"GRANTED",0];
  if(a.valid!==true)return ["DENIED_INVALID",0];
  if(!grant)return ["DENIED_NO_GRANT",0];
  if(use)return [use.a.id===a.id?"IDEMPOTENT_RETRY":"DENIED_CONSUMED",0];
  return ["AUTHORIZED",1];
 }
 const counts={},mutants=["ignore-invalid","ignore-grant","ignore-used","retry-effect"], detected={},examples={};let comparisons=0,violations=0,leaves=0;
 function walk(s,history,depth){
  if(depth===4){leaves++;return}
  for(const a of alphabet){
   const [n,out,effect]=candidate(s,a,"none"),[expected,expectedEffect]=oracle(history,a);
   comparisons++;counts[out]=(counts[out]||0)+1;
   if(out!==expected||effect!==expectedEffect)violations++;
   const prior=history.filter(e=>e.a.ctx===a.ctx&&e.effect===1).length;
   if(prior+effect>1)violations++;
   for(const mut of mutants){
    const [,o,e]=candidate(s,a,mut);
    if(o!==expected||e!==expectedEffect){detected[mut]=(detected[mut]||0)+1;if(!examples[mut])examples[mut]={history:history.map(x=>x.a),action:a,expected,expectedEffect,observed:o,observedEffect:e}}
   }
   walk(n,[...history,{a,out,effect}],depth+1);
  }
 }
 walk(initial(),[],0);
 return {alphabetSize:alphabet.length,maxHistoryLength:4,leafHistories:leaves,transitionComparisons:comparisons,violations,outcomes:counts,mutantDisagreements:detected,firstCounterexamples:examples};
}
const result=experiment();
console.log(JSON.stringify(result,null,2));
if(result.violations!==0||Object.keys(result.mutantDisagreements).length!==4||result.transitionComparisons!==11110)process.exitCode=1;
