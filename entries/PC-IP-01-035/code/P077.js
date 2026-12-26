'use strict'
const assert=require('node:assert/strict')
const R=Array.from({length:16},(_,i)=>i),all=65535
const pc=[0],xo=[0],f=Array(65536).fill(0),H=[]
for(let t=1;t<=all;t++){
 const b=t&-t
 pc[t]=1+pc[t^b];xo[t]=xo[t^b]^Math.log2(b)
 if(pc[t]===4&&!xo[t])f[t]=1
}
for(const i of R)for(let t=0;t<=all;t++)if(t>>i&1)f[t]+=f[t^(1<<i)]
const best=Array(10).fill(0),counts=best.slice()
let stars=0,pairs=0,seven=0,starMax=0,pairMax=0
for(let t=0;t<=all;t++)if(pc[t]<=9){
 const n=pc[t]
 best[n]=Math.max(best[n],f[t]);counts[n]++
 if(n===8&&f[t]===14)H.push(t)
 if(n!==9)continue
 assert.equal(f[t],7+f[t^all])
 for(const i of R)if(t>>i&1){
  const u=1<<i,d=f[t]-f[t^u],c=f[(t^all)|u]-f[t^all]
  assert.equal(d+c,7)
  starMax=Math.max(starMax,d);stars++
  if(d===7)seven++
  for(const j of R)if(j>i&&(t>>j&1)){
   const v=1<<j,r=d-f[t^v]+f[t^u^v]
   assert(r<=3);pairMax=Math.max(pairMax,r);pairs++
  }
 }
}
assert.deepEqual(best,[0,0,0,0,1,1,3,7,14,14])
assert.equal(H.length,30)
let words=0,tests=0,invalid=0
for(let t=0;t<=all;t++)if(pc[t]===8){
 let ok=true

 for(const k of R.slice(1)){
  let v=0
  for(const j of R)if(t>>j&1)v^=(pc[j&k]&1)
  if(v)ok=false
 }
 if(ok)words++
}
for(const h of H)for(const g of H){
 if(g===h)continue
 const n=pc[g&h]
 assert(n===0||n===4)
 tests++;if(!n)invalid++
}
console.log(JSON.stringify({counts,best,stars,seven,starMax,pairs,pairMax,balancedXorZero:words,distinctFlatPairs:tests,disjoint:invalid}))
