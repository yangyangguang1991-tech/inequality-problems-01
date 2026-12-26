"use strict"
const assert=require('node:assert/strict')
const parity=x=>{let a=0;for(;x;x>>=1)a^=x&1;return a}
let patterns=0,bases=0,rows=[]
for(const m of [4,6,8]){
 const q=1<<m,N=q*q,T=new Int32Array(N),W=[]
 for(let a=0;a<q;a++)for(let v=0;v<2;v++)if(parity(a)===(m/2&v)){
  const b=a^(v?q-1:0),w=a+q*b
  W.push(w);T[w]=1
 }
 assert.equal(W.length,q)
 for(const x of W)for(const y of W)assert(!parity(x&y))
 for(let j=1;j<N;j*=2)for(let x=0;x<N;x++)if(x&j)T[x]+=T[x^j]
 let count=0
 for(let mask=0;mask<N;mask++){
  let rank=0,nonzero=0
  for(let i=0;i<2*m;i++)if(mask>>i&1){
   nonzero++
   if(!T[mask^(1<<i)])throw Error('inconsistent')
  }
  // Binary thresholds 2 on mask, 1 outside. Recover the dimension by elimination.
  const piv=new Int32Array(2*m)
  for(const w of W){
   let a=w&(N-1-mask)
   while(a){
    const i=31-Math.clz32(a)
    if(!piv[i]){rank++;piv[i]=a;break}
    a^=piv[i]
   }
  }
  assert.equal(T[mask],1<<(m-rank))
  if(nonzero===m&&T[mask]===1){assert.equal(T[N-1-mask],1);count++}
 }
 rows.push({m,words:q,patterns:N,bases:count});patterns+=N;bases+=count
}
function count(A,B){
 const n=Math.max(...A,...B),m=A.length
 let r=0n
 for(let v=0;v<n;v++){
  let f=Array(n).fill(0n);f[0]=1n
  for(let i=0;i<m;i++){
   const g=Array(n).fill(0n)
   for(let x=0;x<A[i];x++)if((x^v)<B[i])for(let j=0;j<n;j++)g[j^x]+=f[j]
   f=g
  }
  r+=f[m/2%2?v:0]
 }
 return r
}
let mixed=0
for(let m=4;m<=14;m+=2)for(const s of [1,2,4,8,16])for(const t of [1,2,4,8,16]){
 const a=Array(m).fill(s),b=Array(m).fill(t)
 if(t<=s)for(let i=0;i<3;i++)b[i]=s
 else for(let i=0;i<m;i++)a[i]=b[i]=i<2?s:t
 assert.equal(count(a,b),BigInt(s)**3n*BigInt(t)**BigInt(m-3));mixed++
}
console.log(JSON.stringify({rows,patterns,bases,mixed}))
