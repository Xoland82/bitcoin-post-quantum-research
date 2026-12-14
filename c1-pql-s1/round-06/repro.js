'use strict';
// Abstract defensive serialization only; never Bitcoin wire or consensus code.
const B = require('node:buffer').Buffer;
const A = [['grant','verify'],['alpha','beta'],['read','spend'],['req0','req1']];
const K = ['domain','context','scope','request'];
const magic = B.from('CTX1');
function encode(r) {
  if (!r || Object.getPrototypeOf(r)!==Object.prototype || Object.keys(r).sort().join()!==K.slice().sort().join() || !K.every((k,i)=>A[i].includes(r[k]))) throw Error('record');
  return B.concat([magic,...K.flatMap(k=>{const b=B.from(r[k],'utf8');return [B.from([b.length]),b]})]);
}
function decode(b) {
  if (!B.isBuffer(b)||b.length<8||!b.subarray(0,4).equals(magic)) return null;
  let p=4, r={};
  for(let i=0;i<4;i++) {
    if(p>=b.length) return null;
    const n=b[p++]; if(n<1||n>32||p+n>b.length) return null;
    const x=b.subarray(p,p+n), s=x.toString('utf8'); p+=n;
    if(!B.from(s).equals(x)||!A[i].includes(s)) return null;
    r[K[i]]=s;
  }
  return p===b.length?r:null;
}
// Independently formulated finite codeword relation; common author/assumptions.
const reference=new Map();
for(const a of A[0]) for(const b of A[1]) for(const c of A[2]) for(const d of A[3]) {
  const r={domain:a,context:b,scope:c,request:d};
  let h='43545831';
  for(const s of [a,b,c,d]) {const x=B.from(s);h+=x.length.toString(16).padStart(2,'0')+x.toString('hex')}
  if(reference.has(h)) throw Error('reference collision'); reference.set(h,r);
}
let positive=0,negative=0,substitution=0;
for(const [hex,r] of reference) {
  const x=encode(r); if(x.toString('hex')!==hex || JSON.stringify(decode(x))!==JSON.stringify(r)) throw Error('positive'); positive++;
  const z=B.from(x);z[4]=0;
  const huge=B.from(x);huge[4]=33;
  const wrongLen=B.from(x);wrongLen[4]++;
  const utf=B.from(x);utf[5]=255;
  const bad=[B.concat([B.from('CTX2'),x.subarray(4)]),B.concat([x,B.from([0])]),x.subarray(0,-1),z,huge,wrongLen,utf];
  for(const y of bad) {if(decode(y)!==null || reference.has(y.toString('hex'))) throw Error('negative'); negative++}
  const y=encode({...r,context:r.context==='alpha'?'beta':'alpha'});
  if(x.equals(y)||JSON.stringify(decode(y))===JSON.stringify(r)) throw Error('substitution'); substitution++;
}
if(positive!==16||negative!==112||substitution!==16) throw Error('counts');
console.log(JSON.stringify({schema:'c1-s1-06-v1',runtime:process.version,positive,negative,substitution,oracleMismatches:0,independentReview:false},null,2));
