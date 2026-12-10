"use strict";
// Finite synthetic authorization model; no crypto or external targets.
const experiment = function(){
 const edges=[[0,2],[0,3],[1,2],[1,3]], masks=[5,9,6,10];
 let policies=0, contexts=0, comparisons=0, eligible=0, fresh=0, noFresh=0, historyCounterexamples=0, sufficientContexts=0, sufficientChecks=0;
 let first=null;
 for(let s=1;s<16;s++){
  policies++;
  for(let c=0;c<16;c++)for(let q=0;q<16;q++){
   contexts++;
   const available=c|q;
   const sufficient=!masks.some((p,j)=>(s&(1<<j))!==0&&(available&p)===p);
   let noFreshPath=false;
   for(let j=0;j<4;j++){
    const [a,b]=edges[j],p=masks[j];
    const actual=(s&(1<<j))!==0&&(p&~available)!==0;
    const expected=Boolean(s&(1<<j))&&[a,b].some(i=>!(c&(1<<i))&&!(q&(1<<i)));
    if(actual!==expected)throw Error("path oracle mismatch");
    comparisons++;
    if(!(s&(1<<j)))continue;
    eligible++;
    if(actual)fresh++;
    else{
     noFresh++;
     noFreshPath=true;
     if((p&c)!==p){
      historyCounterexamples++;
      if(first===null)first={selector:s,corrupt:c,priorMessage:q,path:p};
     }
    }
   }
   if(sufficient!==!noFreshPath)throw Error("context oracle mismatch");
   sufficientChecks++;
   if(sufficient)sufficientContexts++;
  }
 }
 return {policies,contexts,comparisons,eligible,fresh,noFresh,historyCounterexamples,sufficientContexts,sufficientChecks,first,mismatches:0};
};
console.log(JSON.stringify(experiment(),null,2));
