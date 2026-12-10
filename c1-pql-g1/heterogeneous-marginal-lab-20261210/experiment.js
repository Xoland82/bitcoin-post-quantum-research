"use strict";
function lab(){
 const states=Array.from({length:16},(_,i)=>{const a=i&1?1:0,b=i&2?1:0,c=i&4?1:0,d=i&8?1:0;return [a,b,c,d,+(a*b+c*d>0),+(a*(b+c)>0)];});
 const choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return Math.round(r);};
 const bounds=(n,a,b,c,d)=>{const l=Math.max(0,a+c-n),u=Math.min(a,c),r=Math.max(0,c+d-n);return [Math.max(0,a+b-n,c+d-n),Math.min(n,Math.min(a,b)+Math.min(c,d)),Math.max(0,a+Math.max(b,c)-n),Math.min(a,b+c),Math.max(r-u,b-n),Math.min(d,c-l,b+d-l)];};
 const out=[];
 for(const n of [4,6,8]){
  const m=n+1,rows=Array.from({length:m**4},()=>({count:0,minX:n+1,maxX:-1,minY:n+1,maxY:-1,minD:n+1,maxD:-n-1}));
  let h=0,checks=0,violations=0,negative=0,rankPositive=0,rankNegative=0,rankAmbiguous=0,rankEqual=0;
  let firstMismatch=null;
  function check(ok,details){checks++;if(!ok){violations++;if(!firstMismatch)firstMismatch=details;}}
  function walk(i,left,a,b,c,d,x,y){
   const t=states[i];if(i===15){a+=left*t[0];b+=left*t[1];c+=left*t[2];d+=left*t[3];x+=left*t[4];y+=left*t[5];h++;const k=((a*m+b)*m+c)*m+d,z=rows[k],delta=x-y,f=bounds(n,a,b,c,d);z.count++;z.minX=Math.min(z.minX,x);z.maxX=Math.max(z.maxX,x);z.minY=Math.min(z.minY,y);z.maxY=Math.max(z.maxY,y);z.minD=Math.min(z.minD,delta);z.maxD=Math.max(z.maxD,delta);check(x>=f[0]&&x<=f[1],{a,b,c,d,x,f});check(y>=f[2]&&y<=f[3],{a,b,c,d,y,f});check(delta>=f[4]&&delta<=f[5],{a,b,c,d,delta,f});if(delta<0)negative++;return;}
   for(let j=0;j<=left;j++)walk(i+1,left-j,a+j*t[0],b+j*t[1],c+j*t[2],d+j*t[3],x+j*t[4],y+j*t[5]);
  }
  walk(0,n,0,0,0,0,0,0);
  for(let a=0;a<=n;a++)for(let b=0;b<=n;b++)for(let c=0;c<=n;c++)for(let d=0;d<=n;d++){
   const z=rows[((a*m+b)*m+c)*m+d],f=bounds(n,a,b,c,d),observed=[z.minX,z.maxX,z.minY,z.maxY,z.minD,z.maxD];check(z.count>0,{a,b,c,d});for(let i=0;i<6;i++)check(f[i]===observed[i],{a,b,c,d,i,expected:f[i],observed:observed[i]});if(f[4]===0&&f[5]===0)rankEqual++;else if(f[4]>=0)rankPositive++;else if(f[5]<=0)rankNegative++;else rankAmbiguous++;
  }
  check(h===choose(n+15,15),{h});check(negative>0,{negative});check(rankPositive+rankNegative+rankAmbiguous+rankEqual===m**4,{rankPositive,rankNegative,rankAmbiguous,rankEqual});
  out.push({n,histograms:h,marginalTuples:m**4,checks,violations,firstMismatch,negativeUniversalRankingCounterexamples:negative,rankClasses:{XNeverWorse:rankPositive,YNeverWorse:rankNegative,bothRankingsPossible:rankAmbiguous,alwaysEqual:rankEqual}});
 }
 return {method:"exact integer full heterogeneous-marginal enumeration and sharp bounds",out};
}
const result=lab();
console.log(JSON.stringify(result,null,2));
if(result.out.some(x=>x.violations!==0))process.exitCode=1;
