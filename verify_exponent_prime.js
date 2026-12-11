// Exact cross-check of the exponent-prime sieve in LUCAS_EXPONENT_PRIME.md.
// Run: node verify_exponent_prime.js [upper-bound]
"use strict";
const limit=Number(process.argv[2]||1000);
function prime(n){if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true}
function mod(a,m){return (a%m+m)%m}
function pow(a,k,m){let b=1n;while(k){if(k%2n)b=b*a%m;a=a*a%m;k/=2n}return b}
let count=0,empty=[],totalRoots=0;
for(let n=31;n<=limit;n+=6){
  if(!prime(n))continue;
  count++;
  const N=BigInt(n),M=N*N,phi=N*(N-1n);
  const inv2=pow(2n,phi-1n,M),inv4=inv2*inv2%M,m=pow(9n,phi-1n,M);
  function mul([a,b],[c,d]){return [mod(a*c-3n*b*d,M),mod(a*d+b*c,M)]}
  let roots=[];
  for(let a=0;a<=(n-1)/2;a++){
    const A=BigInt(a),t=mod((A*A+3n*m*m)*inv4,M);
    let u=0n,v=1n;
    for(let k=1;k<n;k++){const z=mod(A*v-t*u,M);u=v;v=z}
    let b=[A*inv2%M,m*inv2%M],r=[1n,0n],k=N;
    while(k){if(k%2n)r=mul(r,b);b=mul(b,b);k/=2n}
    const U=2n*r[1]*9n%M;
    if(v!==U)throw new Error("Disagreement at "+n+","+a);
    if(v===1n)roots.push(a);
  }
  totalRoots+=roots.length;
  if(!roots.length)empty.push(n);
}
console.log(JSON.stringify({tested:count,no_roots:empty.length,with_roots:count-empty.length,totalRoots,empty},null,2));
