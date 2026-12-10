"use strict";
// Bounded synthetic model; common authorship; no cryptographic operations.
function enumerateFreshness(){
  const edges=[[0,2],[0,3],[1,2],[1,3]];
  const decode=(n)=>new Set([0,1,2,3].filter(i=>Math.floor(n/2**i)%2===1));
  const encode=(values)=>values.reduce((sum,i)=>sum+2**i,0);
  const out={policies:0,contexts:0,comparisons:0,eligible:0,fresh:0,noFresh:0,historyCounterexamples:0,sufficientContexts:0,sufficientChecks:0,first:null,mismatches:0};
  for(let selector=1;selector<16;selector++){
    out.policies++;
    const active=decode(selector);
    for(let corrupt=0;corrupt<16;corrupt++){
      const c=decode(corrupt);
      for(let priorMessage=0;priorMessage<16;priorMessage++){
        const q=decode(priorMessage);
        out.contexts++;
        const freshSlots=new Set([0,1,2,3].filter(i=>!c.has(i)&&!q.has(i)));
        const perEdge=edges.map((edge,j)=>active.has(j)&&edge.some(i=>freshSlots.has(i)));
        let selectedWithoutFresh=0;
        for(let j=0;j<edges.length;j++){
          out.comparisons++;
          const edge=edges[j];
          const reference=active.has(j)&&edge.filter(i=>!c.has(i)).filter(i=>!q.has(i)).length>0;
          if(reference!==perEdge[j])out.mismatches++;
          if(!active.has(j))continue;
          out.eligible++;
          if(reference)out.fresh++;
          else{
            out.noFresh++;
            selectedWithoutFresh++;
            if(edge.some(i=>!c.has(i))){
              out.historyCounterexamples++;
              if(out.first===null)out.first={selector,corrupt,priorMessage,path:encode(edge)};
            }
          }
        }
        const allSelectedFresh=[...active].every(j=>perEdge[j]);
        out.sufficientChecks++;
        if(allSelectedFresh!==(selectedWithoutFresh===0))out.mismatches++;
        if(allSelectedFresh)out.sufficientContexts++;
      }
    }
  }
  return out;
}
console.log(JSON.stringify(enumerateFreshness(),null,2));
