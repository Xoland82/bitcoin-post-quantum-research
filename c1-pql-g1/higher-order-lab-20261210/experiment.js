"use strict";
function lab(){
 const states=Array.from({length:16},(_,i)=>[0,1,2,3].map(k=>(i>>k)&1));
 const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
 const F=states.map(s=>[1,...s,...pairs.map(([i,j])=>s[i]*s[j])]);
 const b=[4,2,2,2,2,1,1,1,1,1,1];
 const objectives=states.map(([a,b,c,d])=>{let x=+(a*b+c*d>0),y=+(a*(b+c)>0);return {X:x,Y:y,Delta:x-y};});
 // Dual inequality: coefficients/3 dot features <= signed objective.
 // Witness weights are integer multiples of 1/24.
 const cases=[
 {id:"X-min",obj:"X",sign:1,coeff:[-1,1,1,1,1,2,-1,-1,-1,-1,2],weights:{1:2,2:2,3:2,4:2,5:2,6:2,8:2,9:2,10:2,12:2,15:4},bound12:4},
 {id:"X-max",obj:"X",sign:-1,coeff:[0,0,0,0,0,-3,0,0,0,0,-3],weights:{0:3,2:3,5:3,7:3,9:3,11:3,12:3,14:3},bound12:6},
 {id:"Y-min",obj:"Y",sign:1,coeff:[0,0,0,0,0,3,0,0,0,0,0],weights:{1:3,2:3,4:3,7:3,9:3,10:3,12:3,15:3},bound12:3},
 {id:"Y-max",obj:"Y",sign:-1,coeff:[0,-3,0,0,0,0,0,0,0,0,0],weights:{0:3,3:3,5:3,6:3,8:3,11:3,13:3,14:3},bound12:6},
 {id:"Delta-min",obj:"Delta",sign:1,coeff:[0,0,0,0,0,0,-3,0,0,0,3],weights:{1:3,3:3,4:3,6:3,8:3,10:3,13:3,15:3},bound12:0},
 {id:"Delta-max",obj:"Delta",sign:-1,coeff:[0,0,0,0,-1,-1,2,1,-1,1,-2],weights:{0:2,1:2,2:2,4:2,7:4,9:2,10:2,11:2,12:2,13:2,14:2},bound12:2}
 ];
 let checks=0,violations=0;
 function check(ok){checks++;if(!ok)violations++;}
 function valid(c){
  let errs=0,n=0;function test(ok){n++;if(!ok)errs++;}
  const w=states.map((_,i)=>c.weights[i]||0);
  for(let i=0;i<16;i++){test(w[i]>=0&&Number.isInteger(w[i]));test(c.coeff.reduce((a,v,j)=>a+v*F[i][j],0)<=3*c.sign*objectives[i][c.obj]);}
  for(let j=0;j<b.length;j++)test(w.reduce((a,v,i)=>a+v*F[i][j],0)===6*b[j]);
  const dual=c.coeff.reduce((a,v,j)=>a+v*b[j],0);
  const primal=w.reduce((a,v,i)=>a+v*objectives[i][c.obj],0);
  test(dual===c.sign*c.bound12);test(primal===2*c.bound12);
  return {checks:n,violations:errs,primalNumerator24:primal,dualSignedNumerator12:dual};
 }
 const records=cases.map(c=>{const v=valid(c);checks+=v.checks;violations+=v.violations;return {...c,...v};});
 const negatives=[{...cases[0],coeff:cases[0].coeff.map((v,i)=>i===0?v+1:v)},{...cases[5],weights:{...cases[5].weights,0:3}},{...cases[4],bound12:1}];
 const negativeControls=negatives.map(c=>{const v=valid(c);check(v.violations>0);return {rejected:v.violations>0,violations:v.violations};});
 // Higher-order parity examples have identical 1-,2-,3-way marginals.
 const subsets=[];for(let mask=1;mask<15;mask++)subsets.push([0,1,2,3].filter(k=>mask&(1<<k)));
 const parity=[0,1].map(p=>{const ids=states.map((s,i)=>s.reduce((a,v)=>a+v,0)%2===p?i:-1).filter(i=>i>=0);for(const q of subsets)check(ids.filter(i=>q.every(k=>states[i][k]===1)).length===8/2**q.length);return {parity:p,ids,XNumerator8:ids.reduce((a,i)=>a+objectives[i].X,0),YNumerator8:ids.reduce((a,i)=>a+objectives[i].Y,0)};});
 check(parity[0].XNumerator8===3&&parity[1].XNumerator8===4);
 check(parity.every(z=>z.YNumerator8===3));
 // Boolean identity and general equal-p pairwise-independence implication.
 for(let i=0;i<16;i++){const [a,b,c,d]=states[i];check(objectives[i].Delta===c*d-a*c+a*b*c*(1-d));}
 return {scope:"exact rational LP primal/dual certificates at equal marginals 1/2 and pair intersections 1/4",featureOrder:["1","A","B","C","D","AB","AC","AD","BC","BD","CD"],checks,violations,records,negativeControls,parity};
}
const result=lab();
console.log(JSON.stringify(result,null,2));
if(result.violations!==0)process.exitCode=1;
