"use strict";
function lab(){
 const out=[];
 const choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return Math.round(r);};
 const states=Array.from({length:16},(_,s)=>{const a=s&1?1:0,b=s&2?1:0,c=s&4?1:0,d=s&8?1:0;return {a,b,c,d,x:+(a*b+c*d>0),y:+(a*(b+c)>0)};});
 for(const n of [4,6,8]){
  const rows=Array.from({length:n+1},(_,k)=>({k,unique:0,ordered:0,minX:n+1,maxX:-1,minY:n+1,maxY:-1,minDelta:n+1,maxDelta:-n-1,xGreater:0,equal:0,yGreater:0}));
  let histograms=0,matched=0,checks=0,violations=0,wrongAlwaysX=0,wrongAbsZero=0;
  const fact=[1];for(let i=1;i<=n;i++)fact[i]=fact[i-1]*i;
  function walk(s,left,a,b,c,d,x,y,mult){
   if(s===15){
    const t=states[s];a+=left*t.a;b+=left*t.b;c+=left*t.c;d+=left*t.d;x+=left*t.x;y+=left*t.y;
    histograms++;if(a!==b||a!==c||a!==d)return;matched++;const k=a,delta=x-y,r=rows[k],w=fact[n]/(mult*fact[left]);
    r.unique++;r.ordered+=w;r.minX=Math.min(r.minX,x);r.maxX=Math.max(r.maxX,x);r.minY=Math.min(r.minY,y);r.maxY=Math.max(r.maxY,y);r.minDelta=Math.min(r.minDelta,delta);r.maxDelta=Math.max(r.maxDelta,delta);r[delta>0?"xGreater":delta<0?"yGreater":"equal"]++;
    const lo=Math.max(0,2*k-n),lim=Math.min(k,n-k);
    for(const ok of [x>=lo&&x<=Math.min(n,2*k),y>=lo&&y<=k,delta>=-lim&&delta<=lim]){checks++;if(!ok)violations++;}
    if(delta<0)wrongAlwaysX++;if(delta!==0)wrongAbsZero++;return;
   }
   const t=states[s];for(let m=0;m<=left;m++)walk(s+1,left-m,a+m*t.a,b+m*t.b,c+m*t.c,d+m*t.d,x+m*t.x,y+m*t.y,mult*fact[m]);
  }
  walk(0,n,0,0,0,0,0,0,1);
  for(const z of rows){let k=z.k,lo=Math.max(0,2*k-n),lim=Math.min(k,n-k);for(const ok of [z.minX===lo,z.maxX===Math.min(n,2*k),z.minY===lo,z.maxY===k,z.minDelta===-lim,z.maxDelta===lim,z.ordered===choose(n,k)**4,z.xGreater+z.equal+z.yGreater===z.unique]){checks++;if(!ok)violations++;}}
  checks+=3;if(histograms!==choose(n+15,15))violations++;if(!wrongAlwaysX)violations++;if(!wrongAbsZero)violations++;
  out.push({denominator:n,histograms,matched,orderedEquivalent:rows.reduce((s,z)=>s+z.ordered,0),checks,violations,negativeControls:{falseUniversalXGreaterOrEqualRejected:wrongAlwaysX,falseEqualAvailabilityRejected:wrongAbsZero},rows});
 }
 return {method:"exact integer enumeration of distinct 16-state histograms",out};
}
const result=lab();
console.log(JSON.stringify(result,null,2));
if(result.out.some(x=>x.violations!==0))process.exitCode=1;
