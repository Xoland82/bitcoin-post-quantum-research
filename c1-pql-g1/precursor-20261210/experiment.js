"use strict";
function experiment(){
 const domains=["A","B","C","D"], cases=[{name:"disjoint",paths:[["A","B"],["C","D"]]},{name:"shared",paths:[["A","B"],["A","C"]]}];
 const out=[];
 for(const c of cases){
  let min=Infinity,cutsets=[],mismatches=0,available=0;const weighted={};
  for(let mask=0;mask<16;mask++){
   const failed=domains.filter((_,i)=>mask&(1<<i));
   const survives=c.paths.some(p=>p.every(d=>!failed.includes(d)));
   const [a,b,d,e]=domains.map(x=>!failed.includes(x));
   const oracle=c.name==="disjoint"?(a&&b)||(d&&e):a&&(b||d);
   mismatches+=Number(survives!==oracle);available+=Number(survives);
   if(!survives){if(failed.length<min){min=failed.length;cutsets=[]}if(failed.length===min)cutsets.push(failed);}
  }
  for(const q of [1,5,9]){
   let numerator=0;for(let mask=0;mask<16;mask++){const f=domains.filter((_,i)=>mask&(1<<i));if(c.paths.some(p=>p.every(d=>!f.includes(d))))numerator+=q**f.length*(10-q)**(4-f.length);}
   const p=10-q;const reference=c.name==="disjoint"?10000-(100-p*p)**2:10*p*(100-q*q);
   if(numerator!==reference)mismatches++;weighted[q]={availabilityNumerator:numerator,denominator:10000,formulaNumerator:reference};
  }
  out.push({name:c.name,geometricEdgeCut:2,domainCut:min,minimalCardinalityCuts:cutsets,availableStates:available,totalStates:16,weighted,mismatches});
 }
 return {cases:out,booleanComparisons:32,weightedComparisons:6,mismatches:out.reduce((s,x)=>s+x.mismatches,0)};
}
const result=experiment(); console.log(JSON.stringify(result,null,2)); if(result.mismatches!==0)process.exitCode=1;
