"use strict";
function experiment(){
 const rows=Array.from({length:5},(_,k)=>({pNumerator:k,denominator:4,matchedDistributions:0,disjoint:{min:5,max:-1},shared:{min:5,max:-1},ordering:{disjointGreater:0,equal:0,sharedGreater:0}}));
 let enumerated=0,comparisons=0,violations=0,reverseWitness=null;
 const available=(s,shared)=>shared?Boolean((s&1)&&((s&2)||(s&4))):Boolean(((s&3)===3)||((s&12)===12));
 for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let c=0;c<16;c++)for(let d=0;d<16;d++){
  enumerated++;const states=[a,b,c,d],counts=[1,2,4,8].map(bit=>states.filter(s=>s&bit).length);
  if(!counts.every(n=>n===counts[0]))continue;
  const k=counts[0],r=rows[k],x=states.filter(s=>available(s,false)).length,y=states.filter(s=>available(s,true)).length;
  r.matchedDistributions++;comparisons+=2;
  for(const [key,n,lo,hi] of [["disjoint",x,Math.max(0,2*k-4),Math.min(4,2*k)],["shared",y,Math.max(0,2*k-4),k]]){
   const z=r[key];if(n<lo||n>hi)violations++;
   if(n<z.min){z.min=n;z.minWitness=states.slice()}if(n>z.max){z.max=n;z.maxWitness=states.slice()}
  }
  r.ordering[x>y?"disjointGreater":x===y?"equal":"sharedGreater"]++;
  if(k===2&&x===0&&y===2&&!reverseWitness)reverseWitness={states,disjoint:x,shared:y,denominator:4};
 }
 for(const r of rows){const k=r.pNumerator;for(const [key,lo,hi] of [["disjoint",Math.max(0,2*k-4),Math.min(4,2*k)],["shared",Math.max(0,2*k-4),k]]){comparisons+=2;if(r[key].min!==lo||r[key].max!==hi)violations++;}}
 return {enumeratedOrderedFourScenarioModels:enumerated,equalMarginalModels:rows.reduce((s,r)=>s+r.matchedDistributions,0),comparisons,violations,reverseWitness,rows};
}
const result=experiment(); console.log(JSON.stringify(result,null,2)); if(result.violations!==0||!result.reverseWitness||result.enumeratedOrderedFourScenarioModels!==65536)process.exitCode=1;
