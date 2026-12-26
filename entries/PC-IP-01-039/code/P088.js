"use strict"
const assert=require("node:assert/strict")
function rank(v){
 const p=new Map()
 for(let x of v)while(x){
  const b=x&(-x)
  if(!p.has(b)){p.set(b,x);break}
  x^=p.get(b)
 }
 return p.size
}
const rows=[]
let planes=0,cubes=0
for(let n=2;n<=6;n++){
 const N=1<<n,F=Array.from({length:N},(_,i)=>i)
 const bit=x=>1n<<BigInt(x)
 const mask=P=>P.reduce((u,i)=>u|bit(i),0n)
 let B=[mask(F)]
 for(let i=0;i<n;i++)B.push(mask(F.filter(x=>(x>>i)&1)))
 let C=B.slice()
 for(let i=0;i<n;i++)for(let j=0;j<i;j++)C.push(B[1+i]&B[1+j])
 let layer=F.map(i=>[i])
 const flats=[]
 for(let k=1;k<=3;k++){
  const next=new Map()
  for(let A of layer)for(let d=1;d<N;d++){
   if(A.includes(A[0]^d))continue
   let Q=[...A,...A.map(x=>x^d)]
   next.set(mask(Q),Q)
  }
  flats[k]=Array.from(next.keys())
  layer=Array.from(next.values())
 }
 for(let l of [0,...F.filter(x=>x>=2&&x<=n)]){
  let S=mask(F.filter(x=>!l||x>=N>>l))
  let size=N-(l?N>>l:0)
  let P=flats[2].filter(q=>(q&S)===q),Q=flats[3].filter(q=>(q&S)===q)
  let a=size-rank(P),b=size-rank(Q)
  assert.equal(a,rank(B.map(x=>x&S)))
  assert.equal(b,rank(C.map(x=>x&S)))
  planes+=P.length;cubes+=Q.length
  rows.push({n,l,size,planes:P.length,cubes:Q.length,affine:a,quadratic:b})
 }
}
console.log(JSON.stringify({domains:rows.length,planes,cubes,rows}))
