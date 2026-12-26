'use strict'
const A=require('node:assert/strict')
const I=[0,1,2,3,4,5,6,7],planes=[],orbit=new Map()
for(const a of I)for(const b of I)for(const c of I){
 const d=a^b^c
 if(a<b&&b<c&&c<d)planes.push([a,b,c,d])
}
A.equal(planes.length,14)
for(let k=0;k<=4;k++){
 const E=I.filter(i=>i<k||i>=k+4),m=Array(16).fill(0)
 for(const p of planes)m[E.reduce((s,i,j)=>s+(p.includes(i)?2**j:0),0)]++
 A.deepEqual(m,m.map((_,j)=>k%2?+(j>0&&j<15):[1,0,2,0,1][j.toString(2).replaceAll('0','').length]))
}
function visit(p,rest){
 if(rest.length){for(const v of rest)visit([...p,v],rest.filter(i=>i!==v));return}
 const F=planes.map(q=>q.map(i=>p[i]).sort()).sort()
 const key=F.join(';')
 if(!orbit.has(key))orbit.set(key,{F,p,count:0})
 orbit.get(key).count++
}
visit([],I)
A.equal(orbit.size,30)
const total=Array.from(orbit.values()).reduce((s,z)=>s+z.count,0)
A.equal(total,40320)
for(const z of orbit.values())A.equal(z.count,1344)
const base=orbit.get(planes.join(';'))
const aff=[]
for(const u of I)for(const v of I)for(const w of I)for(const t of I){
 const a=I.map(i=>t^(i&1?u:0)^(i&2?v:0)^(i&4?w:0))
 if(new Set(a).size===8)aff.push(a)
}
A.equal(aff.length,1344)
let checks=0,optimal=0
for(let mask=0;mask<128;mask++){
 const x=[8]
 for(let j=0;j<7;j++)x.push(x[j]-((mask>>j)&1))
 const sortedSum=z=>z.F.reduce((s,f)=>s+f.reduce((p,i)=>p*x[i],1),0)
 const best=sortedSum(base)
 const words=new Set(aff.map(a=>a.map(i=>x[i]).join()))
 for(const z of orbit.values()){
  const sum=sortedSum(z)
  A(sum<=best)
  A.equal(sum===best,words.has(z.p.map(i=>x[i]).join()))
  checks++
  if(sum===best)optimal++
 }
}
const census=[0,0,0],assert=A
// Eight points in a four-bit space. The argument in the text works in every dimension.
const J=Array.from({length:16},(_,i)=>i)
for(let m=0;m<65536;m++){
 const B=J.filter(i=>m&(1<<i))
 if(B.length!==8)continue
 const R=J.slice(1).filter(h=>B.every(i=>B.includes(i^h)))
 const actual=[]
 for(let a=0;a<8;a++)for(let b=a+1;b<8;b++)for(let c=b+1;c<8;c++){
  const d=B.indexOf(B[a]^B[b]^B[c]);if(d>c)actual.push([a,b,c,d])
 }
 if(R.length===0){census[0]++;continue}
 if(R.length===7){assert.equal(actual.length,14);census[2]++;continue}
 assert.equal(R.length,1)
 assert.equal(actual.length,6)
 for(const p of actual)for(const i of p)assert(p.some(j=>(B[i]^B[j])===R[0]))
 census[1]++
}
assert.equal(census.reduce((x,y)=>x+y),12870)
console.log(JSON.stringify({types:5,planes:planes.length,total,designs:orbit.size,affine:aff.length,checks,optimal,census}))
