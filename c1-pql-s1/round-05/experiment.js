"use strict";
// Synthetic defensive research. No cryptographic or Bitcoin runtime implementation.
function experiment() {
  const tuples = [];
  for (const context of ["A","B"]) for (const epoch of [0,1]) for (const request of [0,1]) tuples.push({context,epoch,request});
  const states = ["VALID","INVALID","ERROR","UNKNOWN","MALFORMED","ABSENT"];
  const provenance = ["TRUSTED","UNTRUSTED","UNKNOWN"];
  const authorities = ["CURRENT","REVOKED","UNKNOWN"];
  const witnesses = ["VALID","INVALID","ERROR","UNKNOWN","ABSENT"];
  const typed = new Set(states.slice(0,4));
  function candidate(q,r,p,a,w,mutant="none") {
    let v = "UNKNOWN";
    const bound = r !== null && q.context===r.context && q.epoch===r.epoch && q.request===r.request;
    if (p==="TRUSTED" && r!==null && (bound || mutant==="ignore_binding") && typed.has(r.status)) v=r.status;
    if (mutant==="trust_witness" && w==="VALID") v="VALID";
    if (mutant==="error_as_valid" && v==="ERROR") v="VALID";
    if (mutant==="unknown_as_valid" && v==="UNKNOWN") v="VALID";
    return {verdict:v,eligible:v==="VALID" && (a==="CURRENT" || mutant==="ignore_authority")};
  }
  // Reference relation is constructed independently by enumerating the permitted receipt tuples.
  const key=(x)=>[x.context,x.epoch,x.request].join(":");
  const reference=new Map();
  for (const t of tuples) for(const v of states.slice(0,4)) reference.set("TRUSTED|"+key(t)+"|"+key(t)+"|"+v,v);
  const allow=new Set(tuples.map(t=>"TRUSTED|"+key(t)+"|"+key(t)+"|VALID|CURRENT"));
  const names=["trust_witness","error_as_valid","unknown_as_valid","ignore_binding","ignore_authority"];
  const defects=Object.fromEntries(names.map(n=>[n,{mismatches:0,false_eligible:0,first:null}]));
  const verdict_counts={VALID:0,INVALID:0,ERROR:0,UNKNOWN:0};
  let cases=0,mismatches=0,eligible=0,witness_changes=0;
  for(const q of tuples) for(const t of tuples) for(const status of states) for(const p of provenance) for(const a of authorities){
    const r=status==="ABSENT"?null:{...t,status};
    const k=p+"|"+key(q)+"|"+(r?key(r):"ABSENT")+"|"+status;
    const expected={verdict:reference.get(k)||"UNKNOWN",eligible:allow.has(k+"|"+a)};
    const baseline=candidate(q,r,p,a,"ABSENT");
    for(const w of witnesses){
      const actual=candidate(q,r,p,a,w); cases++;
      verdict_counts[actual.verdict]++; eligible+=Number(actual.eligible);
      mismatches+=Number(actual.verdict!==expected.verdict||actual.eligible!==expected.eligible);
      witness_changes+=Number(actual.verdict!==baseline.verdict||actual.eligible!==baseline.eligible);
      for(const m of names){
        const x=candidate(q,r,p,a,w,m);
        if(x.verdict!==expected.verdict||x.eligible!==expected.eligible){
          const d=defects[m];d.mismatches++;
          d.false_eligible+=Number(x.eligible&&!expected.eligible);
          if(!d.first)d.first={q,r,p,a,w,expected,actual:x};
        }
      }
    }
  }
  const q=tuples[0], receipt={...q,status:"VALID"};
  const controls={
    trusted_bound_current:candidate(q,receipt,"TRUSTED","CURRENT","INVALID"),
    witness_only:candidate(q,null,"UNKNOWN","CURRENT","VALID"),
    untrusted_receipt:candidate(q,receipt,"UNTRUSTED","CURRENT","VALID"),
    malformed_status:candidate(q,{...q,status:true},"TRUSTED","CURRENT","VALID"),
    missing_status:candidate(q,{...q},"TRUSTED","CURRENT","VALID"),
    wrong_context:candidate(q,{...receipt,context:"B"},"TRUSTED","CURRENT","VALID"),
    wrong_epoch:candidate(q,{...receipt,epoch:1},"TRUSTED","CURRENT","VALID"),
    wrong_request:candidate(q,{...receipt,request:1},"TRUSTED","CURRENT","VALID"),
    error:candidate(q,{...q,status:"ERROR"},"TRUSTED","CURRENT","VALID"),
    invalid:candidate(q,{...q,status:"INVALID"},"TRUSTED","CURRENT","VALID"),
    unknown:candidate(q,{...q,status:"UNKNOWN"},"TRUSTED","CURRENT","VALID"),
    revoked:candidate(q,receipt,"TRUSTED","REVOKED","VALID"),
    unknown_authority:candidate(q,receipt,"TRUSTED","UNKNOWN","VALID")
  };
  if(cases!==17280 || mismatches || witness_changes || eligible!==40 || !names.every(n=>defects[n].false_eligible>0) || !controls.trusted_bound_current.eligible || Object.entries(controls).some(([k,v])=>k!=="trusted_bound_current"&&v.eligible)) throw Error(JSON.stringify({cases,mismatches,witness_changes,eligible,defects,controls}));
  return {schema:"c1-s1-05-typed-verifier-v1",cases,mismatches,eligible,verdict_counts,witness_changes,defects,controls};
}
console.log(JSON.stringify(experiment(), null, 2));
