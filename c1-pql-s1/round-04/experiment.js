"use strict";
function lab(){
 const actions=["SNAPSHOT","CRASH","RESTORE","ANCHOR_OFF","ANCHOR_ON","ROTATE","MATCH","WRONG","STALE"];
 const modes=["SAFE","TRUST_BACKUP","ALLOW_OFFLINE_COMMIT","ROTATION_REOPENS","REEXECUTE_RETRY"];
 const copy=x=>x===null?null:{...x};
 function candidate(initial,mode){
  return {anchor:{used:initial,revoked:false},local:{used:initial,revoked:false},backup:null,online:true,effects:0,mode};
 }
 function step(s,a){
  s={...s,anchor:copy(s.anchor),local:copy(s.local),backup:copy(s.backup)};
  const finish=v=>[s,v];
  if(a==="SNAPSHOT"){if(!s.local)return finish("DENY");s.backup=copy(s.local);return finish("SAVED");}
  if(a==="CRASH"){s.local=null;return finish("CRASHED");}
  if(a==="ANCHOR_OFF"){s.online=false;return finish("OFFLINE");}
  if(a==="ANCHOR_ON"){s.online=true;return finish("ONLINE");}
  if(a==="RESTORE"){
   if(!s.online){s.local=null;return finish("DENY");}
   s.local=copy(s.mode==="TRUST_BACKUP"&&s.backup?s.backup:s.anchor);return finish("RESTORED");
  }
  if(a==="ROTATE"){
   if(!s.online)return finish("DENY");
   s.anchor=s.mode==="ROTATION_REOPENS"?{used:false,revoked:false}:{used:s.anchor.used,revoked:true};
   if(s.local)s.local=copy(s.anchor);return finish("ROTATED");
  }
  if(!s.local||(!s.online&&s.mode!=="ALLOW_OFFLINE_COMMIT")||a!=="MATCH")return finish("DENY");
  const auth=s.mode==="TRUST_BACKUP"||!s.online?s.local:s.anchor;
  if(auth.revoked)return finish("DENY");
  if(auth.used){if(s.mode==="REEXECUTE_RETRY")s.effects++;return finish("RETRY");}
  s.effects++;s.local={...s.local,used:true};
  if(s.online)s.anchor={...s.anchor,used:true};
  return finish("ACCEPT");
 }
 // Oracle uses only chronological input history and independently derived events.
 function oracle(initial,history){
  let online=true,local=true,used=initial,revoked=false,effects=0,backup=false,last="";
  for(const a of history){
   if(a==="ANCHOR_OFF"){online=false;last="OFFLINE";}
   else if(a==="ANCHOR_ON"){online=true;last="ONLINE";}
   else if(a==="CRASH"){local=false;last="CRASHED";}
   else if(a==="SNAPSHOT"){last=local?"SAVED":"DENY";if(local)backup=true;}
   else if(a==="RESTORE"){local=online;last=online?"RESTORED":"DENY";}
   else if(a==="ROTATE"){last=online?"ROTATED":"DENY";if(online)revoked=true;}
   else if(!online||!local||revoked||a!=="MATCH")last="DENY";
   else if(used)last="RETRY";
   else{used=true;effects++;last="ACCEPT";}
  }
  return {online,local,used,revoked,effects,backup,last};
 }
 let checks=0,violations=0,prefixes=0,leaves=0,firstMismatch=null;
 const outcomes={},mutants=Object.fromEntries(modes.slice(1).map(m=>[m,{mismatchPrefixes:0,first:null}]));
 const assert=(ok,context)=>{checks++;if(!ok){violations++;if(firstMismatch===null)firstMismatch=context;}};
 function walk(initial,history,states,depth){
  if(depth===5){leaves++;return;}
  for(const a of actions){
   const next=states.map(s=>step(s,a)),hist=[...history,a],o=oracle(initial,hist),[s,v]=next[0];prefixes++;
   assert(v===o.last&&s.effects===o.effects&&s.anchor.used===o.used&&s.anchor.revoked===o.revoked&&s.online===o.online&&!!s.local===o.local&&!!s.backup===o.backup,{initial,hist,v,o,s});
   assert(s.effects<=(initial?0:1),{initial,hist,effects:s.effects});
   assert(!(v==="ACCEPT"&&!s.online),{initial,hist,v});
   assert(!(v==="ACCEPT"&&s.anchor.revoked),{initial,hist,v});
   assert(!states[0].anchor.used||s.anchor.used,{initial,hist});
   assert(!states[0].anchor.revoked||s.anchor.revoked,{initial,hist});
   outcomes[v]=(outcomes[v]||0)+1;
   for(let i=1;i<next.length;i++){
    const [m,mv]=next[i];if(mv!==o.last||m.effects!==o.effects||m.anchor.used!==o.used||m.anchor.revoked!==o.revoked){
     let z=mutants[modes[i]];z.mismatchPrefixes++;if(!z.first)z.first={initial,history:hist,expected:{decision:o.last,effects:o.effects,used:o.used,revoked:o.revoked},actual:{decision:mv,effects:m.effects,used:m.anchor.used,revoked:m.anchor.revoked}};
    }
   }
   walk(initial,hist,next.map(x=>x[0]),depth+1);
  }
 }
 for(const initial of [false,true])walk(initial,[],modes.map(m=>candidate(initial,m)),0);
 function play(h){let s=candidate(false,"SAFE");for(const a of h)[s]=step(s,a);return s;}
 const unused=play(["SNAPSHOT","CRASH","ANCHOR_OFF"]),consumed=play(["SNAPSHOT","MATCH","CRASH","ANCHOR_OFF"]);
 const obs=s=>({local:s.local,backup:s.backup,online:s.online});
 const indistinguishable=JSON.stringify(obs(unused))===JSON.stringify(obs(consumed))&&unused.anchor.used!==consumed.anchor.used;
 assert(indistinguishable,{unused,consumed});
 for(const v of Object.values(mutants))assert(v.mismatchPrefixes>0,v);
 assert(leaves===2*9**5,{leaves});assert(prefixes===2*[1,2,3,4,5].reduce((z,k)=>z+9**k,0),{prefixes});
 const regressionHistory=["SNAPSHOT","MATCH","CRASH","RESTORE","MATCH"],run=m=>{let s=candidate(false,m);const decisions=[];for(const a of regressionHistory){let v;[s,v]=step(s,a);decisions.push(v);}return {decisions,effects:s.effects};};
 const regression={history:regressionHistory,safe:run("SAFE"),staleBackupVariant:run("TRUST_BACKUP")};
 assert(regression.safe.effects===1&&regression.staleBackupVariant.effects===2,regression);
 return {scope:"synthetic single fixed grant, trusted non-rollbackable atomic authoritative record, local cache and snapshot, one-way rotation/revocation",depth:5,actions,initialStates:2,leaves,prefixes,checks,violations,firstMismatch,outcomes,mutants,indistinguishability:{sameLocalObservation:indistinguishable,observation:obs(unused),unusedAnchor:unused.anchor,consumedAnchor:consumed.anchor},regression};
}
const result=lab();
console.log(JSON.stringify(result,null,2));
if(result.violations!==0)process.exitCode=1;
