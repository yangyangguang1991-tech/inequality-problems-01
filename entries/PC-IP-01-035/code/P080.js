"use strict"
const assert=require("node:assert/strict")
const odd=n=>{let a=0;for(;n;n>>=1)a^=n&1;return a}
const rows=[]
for(const d of [2,4,8,16,32]){
 let vectors=0, diagonal=0, nonzero=0, products=0, comparisons=0
 for(let a=1;a<d;a++){
  const pairs=Array.from({length:d},(_,i)=>[i,i^a]).filter(([i,j])=>i<j)
  const at=[],dir=[]
  for(const [i,j] of pairs)for(const [p,q] of pairs){
   at.push(j^q);dir.push(Math.min(i^p,i^q))
  }
  const n=at.length,K=new Int32Array(n*n)
  for(let b=0;b<d;b++)if(odd(a&b)){
   vectors++
   const v=at.map(j=>1-2*odd(j&b))
   for(let i=0;i<n;i++)for(let j=0;j<n;j++)K[i*n+j]+=v[i]*v[j]
   products+=n*n
  }
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){
   const e=Number(dir[i]===dir[j])
   assert.equal(2*K[i*n+j],d*e)
   comparisons++; nonzero+=e
   if(i===j)diagonal+=e
  }
 }
 assert.equal(vectors,d*(d-1)/2)
 assert.equal(diagonal,(d-1)*(d/2)**2)
 assert.equal(nonzero,diagonal*d/2)
 rows.push({d,vectors,products,comparisons,nonzero})
}
console.log(JSON.stringify({rows,comparisons:rows.reduce((s,r)=>s+r.comparisons,0)}))
