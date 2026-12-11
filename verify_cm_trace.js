// Exact independent count of auxiliary-prime traces used in DISTINCT_EXPONENT_CM.md.
// Run: node verify_cm_trace.js
"use strict";
const mod=(a,q)=>(a%q+q)%q;
const cases=[[5,[-4,0,4]],[7,[0]],[11,[0]],[13,[-5,5]],[17,[-8,8]],[37,[-11,11]]];
for(const [q,targets] of cases){
  const chi=Array(q).fill(-1); chi[0]=0;
  for(let i=1;i<q;i++)chi[i*i%q]=1;
  let t27=0,t288=0;
  for(let x=0;x<q;x++){
    t27-=chi[mod(1+4*(x*x*x-7),q)]; // y^2+y=x^3-7
    t288-=chi[mod(x*x*x+3*x,q)];    // y^2=x^3+3x
  }
  const counts=Object.fromEntries(targets.map(t=>[t,[0,0,0]]));
  for(let u=0;u<q;u++)for(let v=0;v<q;v++){
    if(!mod(u*u*u+v*v*v*v,q))continue;
    let tr=0;
    for(let x=0;x<q;x++)tr-=chi[mod(x*x*x+3*u*x-2*v*v,q)];
    if(Object.hasOwn(counts,tr))counts[tr][u===0?0:v===0?1:2]++;
  }
  console.log(JSON.stringify({q,t27,t288,twists27:[-2,6].map(d=>chi[mod(d,q)]*t27),counts}));
}
