"use strict"
const assert=require('node:assert/strict')
const xor=a=>a.reduce((x,y)=>x^y,0)
const rows=[]
for(let n=1;n<=4;n++){
 const d=1<<n
 let total=0,small=0,edges=0
 for(let mask=1;mask<1<<d;mask+=2){
  const A=Array.from({length:d},(_,i)=>i).filter(i=>(mask>>i)&1)
  const T=new Set(A.flatMap(a=>A.map(b=>a^b)))
  total++
  if(2*T.size<3*A.length){
   small++
   for(const a of T)for(const b of T){assert(T.has(a^b));edges++}
  }
 }
 rows.push({n,total,small,edges})
}
let configurations=0,candidates=0
for(let mask=0;mask<256;mask++){
 const A=Array.from({length:8},(_,i)=>i).filter(i=>mask>>i&1)
 if(A.length>2)continue
 const rest=Array.from({length:8},(_,i)=>i).filter(i=>!(mask>>i&1))
 let count=0
 for(let B=0;B<256;B++){
  const b=rest.filter(i=>B>>i&1)
  if((B&mask)||b.length!==4)continue
  candidates++
  if(xor(b)!==0)count++
 }
 assert(count>0);configurations++
}
let rect=0
for(let n=2;n<=128;n++)for(let i=1;i<=n;i++)for(let j=i;j<=n;j++){
 let x=0
 for(let a=0;a<i;a++)if((a^1)<j)x++
 assert.equal(x,i<j?i:2*Math.floor(i/2));rect++
}
console.log(JSON.stringify({rows,configurations,candidates,rect}))
