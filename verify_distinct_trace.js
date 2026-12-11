// Exact finite trace sieve; all integer operations are safe in JS Number
// because the largest field has size 37. Run: node verify_distinct_trace.js.
"use strict";
const models={"27a1":[0,0,1,0,-7],"54a1":[1,-1,0,12,8],"96a1":[0,1,0,-2,0],"288a1":[0,0,0,3,0],"864a1":[0,0,0,-3,6],"864b1":[0,0,0,-24,48],"864c1":[0,0,0,24,-16]};
const mod=(a,q)=>(a%q+q)%q;
const D=[-6,-3,-2,-1,1,2,3,6];
let candidates=[];
for(const name of Object.keys(models)){
  const twists=name==="27a1"?[-2,6]:name==="54a1"?[1,-3]:name==="96a1"?[-3,6]:D;
  for(const d of twists)candidates.push([name,d]);
}
const steps=[];
for(const q of [5,7,11,13,17,19,37]){
  const chi=Array(q).fill(-1);chi[0]=0;
  for(let x=1;x<q;x++)chi[x*x%q]=1;
  const T=new Set([chi[mod(-3,q)]*(q+1)]);
  for(let u=0;u<q;u++)for(let v=0;v<q;v++){
    if(!mod(u*u*u+v*v*v*v,q))continue;
    let trace=0;
    for(let x=0;x<q;x++)trace-=chi[mod(x*x*x+3*u*x-2*v*v,q)];
    T.add(trace);
  }
  const traces={};
  for(const [name,[a1,a2,a3,a4,a6]] of Object.entries(models)){
    let trace=0;
    for(let x=0;x<q;x++)
      trace-=chi[mod((a1*x+a3)**2+4*(x*x*x+a2*x*x+a4*x+a6),q)];
    traces[name]=trace;
  }
  let maxdiff=0;
  candidates=candidates.filter(([name,d])=>{
    const target=chi[mod(d,q)]*traces[name];
    if(T.has(target))return true;
    const diff=Math.max(...[...T].map(t=>Math.abs(target-t)));
    if(diff>=47)throw new Error("Insufficient uniform bound");
    maxdiff=Math.max(maxdiff,diff);
    return false;
  });
  steps.push({q,remaining:candidates.length,maxdiff});
}
if(candidates.length!==13)throw new Error("Unexpected candidate count");
console.log(JSON.stringify({steps,candidates},null,2));
