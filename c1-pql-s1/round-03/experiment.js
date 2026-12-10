"use strict";
function lab(){
 const kinds=["MATCH","INVALID_VERIFIER","WRONG_REQUEST","STALE_VERSION"];
 const modes=["SAFE","PREPARE_ONLY","REEXECUTE_RETRY","IGNORE_REQUEST","IGNORE_VERIFIER","IGNORE_VERSION"];
 function schedules(n,rev){
  const out=[];function go(prep,done,rv,seq){
   if(done===(1<<n)-1&&(!rev||rv)){out.push(seq);return;}
   for(let i=0;i<n;i++){let bit=1<<i;if(!(prep&bit))go(prep|bit,done,rv,[...seq,["P",i]]);else if(!(done&bit))go(prep,done|bit,rv,[...seq,["C",i]]);}
   if(rev&&!rv)go(prep,done,true,[...seq,["R",-1]]);
  }go(0,0,false,[]);return out;
 }
 function run(seq,types,initial,mode){
  let used=initial,epoch=0,effects=0;const prepared=[],trace=[];
  function verdict(type){
   const req=type!=="WRONG_REQUEST"||mode==="IGNORE_REQUEST";
   const verified=type!=="INVALID_VERIFIER"||mode==="IGNORE_VERIFIER";
   const ver=(type!=="STALE_VERSION"&&epoch===0)||mode==="IGNORE_VERSION";
   if(!req||!verified||!ver)return "DENY";
   return used?"RETRY":"ACCEPT";
  }
  for(const [op,i] of seq){
   if(op==="P"){prepared[i]=verdict(types[i]);continue;}
   if(op==="R"){epoch=1;continue;}
   let v=mode==="PREPARE_ONLY"?prepared[i]:verdict(types[i]);
   if(v==="ACCEPT"||(v==="RETRY"&&mode==="REEXECUTE_RETRY")){effects++;used=true;}
   trace.push([i,v,effects]);
  }
  return {trace,effects};
 }
 function reference(seq,types,initial){
  let effects=0,revoked=false;const trace=[];
  for(const [op,i] of seq){
   if(op==="R"){revoked=true;continue;}
   if(op!=="C")continue;
   const admissible=types[i]==="MATCH"&&!revoked;
   let v="DENY";
   if(admissible){if(initial||effects>0)v="RETRY";else{effects++;v="ACCEPT";}}
   trace.push([i,v,effects]);
  }
  return {trace,effects};
 }
 let checks=0,violations=0,histories=0,progressEligible=0,zeroEffects=0,oneEffect=0;
 const scheduleCounts=[],mutants=Object.fromEntries(modes.slice(1).map(m=>[m,{mismatchHistories:0,first:null}]));
 const assert=ok=>{checks++;if(!ok)violations++;};
 for(const n of [2,3])for(const rev of [false,true]){
  const ss=schedules(n,rev);scheduleCounts.push({requests:n,revocation:rev,schedules:ss.length});
  assert(ss.length===(n===2?(rev?30:6):(rev?630:90)));
  for(let k=0;k<4**n;k++){
   const types=Array.from({length:n},(_,i)=>kinds[(k>>(2*i))&3]);
   for(const initial of [false,true])for(const seq of ss){
    histories++;const ref=reference(seq,types,initial),actual=run(seq,types,initial,"SAFE");
    assert(JSON.stringify(actual)===JSON.stringify(ref));
    assert(actual.effects<=1);
    assert(!initial||actual.effects===0);
    const firstR=seq.findIndex(x=>x[0]==="R");
    const eligible=!initial&&seq.some(([op,i],j)=>op==="C"&&types[i]==="MATCH"&&(firstR<0||j<firstR));
    assert(actual.effects===(eligible?1:0));
    if(eligible)progressEligible++;
    if(actual.effects===0)zeroEffects++;else if(actual.effects===1)oneEffect++;
    for(const mode of modes.slice(1)){
     const m=run(seq,types,initial,mode);
     if(JSON.stringify(m)!==JSON.stringify(ref)){let z=mutants[mode];z.mismatchHistories++;if(!z.first)z.first={types,initial,seq,expected:ref,actual:m};}
    }
   }
  }
 }
 for(const v of Object.values(mutants))assert(v.mismatchHistories>0);
 assert(zeroEffects+oneEffect===histories);
 return {scope:"finite abstract one-use grant, exact request, trusted Boolean verifier, atomic commit, optional single revocation",scheduleCounts,histories,checks,violations,progressEligible,zeroEffects,oneEffect,mutants};
}
const result=lab();
console.log(JSON.stringify(result,null,2));
if(result.violations!==0)process.exitCode=1;
