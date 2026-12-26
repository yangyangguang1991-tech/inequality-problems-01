'use strict'
const assert=require('node:assert/strict')
const seq=n=>Array.from({length:n},(_,i)=>i)
function parity(x){let p=0;for(;x;x&=x-1)p^=1;return p}
function weight(x){let p=0;for(;x;x&=x-1)p++;return p}
function words(m){
 const a=[]
 for(let v=0;v<2;v++)for(let x=0;x<(1<<m);x++)
   if(parity(x)===((m/2)&v))a.push(x|((x^(v*((1<<m)-1)))<<m))
 return a
}
function checkK(m){
 const a=words(m)
 assert.equal(a.length,1<<m)
 for(const x of a)for(const y of a)assert(!parity(x&y))
 const q=new Set(a)
 for(let x=0;x<(1<<m);x++)for(let y=0;y<(1<<m);y++){
  let z=0
  // I, Z, X and Y in the computational basis
  if(x===y)z+=1+(-1)**weight(y)
  if((x^y)===(1<<m)-1)z+=1+(-1)**(m/2+weight(y))
  assert.equal(z,2*Number(q.has(x|(y<<m))))
 }
 return a
}
let tests=0
function verifyCounts(m){
 const a=checkK(m)
 const N=2*m,idx=seq(N)
 let seed=251
 function pick(){seed=(seed*48271)%2147483647;return seed}
 for(let k=0;k<70;k++){
  const r=idx.map(()=>k<35?1<<(pick()%3):1+pick()%4)
  // Information sets via successive reduction of the unobserved kernel.
  let nulls=a.slice(),chosen=[],bound=1
  for(let i of idx.slice().sort((i,j)=>r[i]-r[j])){
   const next=nulls.filter(w=>!((w>>i)&1))
   if(next.length<nulls.length){chosen.push(i);bound*=r[i];nulls=next}
  }
  assert.equal(chosen.length,m)
  const mask=chosen.reduce((s,i)=>s+(1<<i),0)
  assert.equal(new Set(a.map(w=>w&~mask)).size,1<<m)
  let cnt=0
  for(const x of a)for(const y of a){
   let ok=true
   for(const i of idx)if(2*((x>>i)&1)+((y>>i)&1)>=r[i]){ok=false;break}
   cnt+=Number(ok)
  }
  assert(cnt<=bound&&bound<=8*(m-1)*cnt)
  if(k<35)assert.equal(cnt,bound)
  tests++
 }
}
for(const m of [4,6,8])verifyCounts(m)
function xorCount(mu,m){
 const a=words(m),idx=seq(2*m)
 let n=0n
 for(const x of a)for(const y of a){
  let v=1n
  for(const i of idx)v*=mu[2*((x>>i)&1)+((y>>i)&1)]
  n+=v
 }
 return n
}
function direct(mu,m){
 let t=0n
 for(let v=0;v<4;v++)for(let f=0;f<4;f++){
  let z=0n
  for(let i=0;i<4;i++)z+=(parity(f&i)?-1n:1n)*mu[i]*mu[i^v]
  t+=z**BigInt(m)
 }
 return t
}
let identities=0
for(const m of [4,6,8])for(const mu of [[5n,4n,2n,1n],[8n,3n,3n,0n],[3n,2n,2n,2n]]){
 assert.equal(4n*xorCount(mu,m),direct(mu,m));identities++
}
console.log(JSON.stringify({tests,identities}))
