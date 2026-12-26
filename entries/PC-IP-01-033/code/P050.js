"use strict"
const assert=require("node:assert/strict")
const choose=(a,n)=>n===0?[[]]:a.flatMap((x,i)=>choose(a.slice(i+1),n-1).map(t=>[x,...t]))
const idx=n=>Array.from({length:n},(_,i)=>i)
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0)
const sub=(a,b)=>a.every(j=>b.includes(j))
const inv=t=>t.reduce((s,x,i)=>s+t.slice(i+1).filter(y=>y<x).length,0)
const equal=(a,b)=>a.length===b.length&&sub(a,b)
let entries=0
for(let r=0;r<=4;r++){
  const middle=choose(idx(2*r),r),lower=r?choose(idx(2*r),r-1):[],below=r>1?choose(idx(2*r),r-2):[]
  const L=lower.map(i=>middle.map(j=>Number(sub(i,j))))
  const V=lower.map(i=>below.map(j=>Number(sub(j,i))))
  for(let i=0;i<lower.length;i++)for(let j=0;j<lower.length;j++)
    assert.equal(dot(L[i],L[j])-dot(V[i],V[j]),2*Number(i===j))
  for(const I of middle)for(const J of middle){
    let sum=0
    for(let u=0;u<=r;u++)for(const T of choose(I,u))if(sub(T,J))sum+=(-1)**u
    assert.equal(sum,Number(!I.some(v=>J.includes(v))))
    entries++
  }
}
const all=idx(8),four=choose(all,4)
let flips=0,planes=0,flatTests=0
for(const I of four){
 if(I.reduce((a,b)=>a^b,0)===0){
  const Ic=all.filter(i=>!I.includes(i))
  assert.equal(Ic.reduce((a,b)=>a^b,0),0);assert.equal(inv([...I,...Ic])%2,0);planes++
 }
 for(const J of four){
  const P=I.filter(i=>!J.includes(i)),Q=J.filter(i=>!I.includes(i))
  const R=I.filter(i=>J.includes(i)),T=all.filter(i=>!I.includes(i)&&!J.includes(i))
  assert.equal((inv([...P,...R,...Q,...T])+inv([...Q,...R,...P,...T]))%2,R.length%2)
  assert.equal(equal(R,T),R.length===0)
  flips++
 }
}
assert.equal(planes,14)
for(const I of four)for(const U of choose(all,3)){
 const sign=U.reduce((v,i)=>v*(I.includes(i)?1:-1),1)
 let rep=0
 for(const T of choose(I,3)){
   const r=T.filter(i=>U.includes(i)).length
   rep+=96*Number(r===3)-24*r*(r-1)/2+8*r-3
 }
 assert.equal(rep,12*sign);flatTests++
}
const masks=idx(16),cube=new Map()
for(const F of choose(masks,4)){
 const xor=F.reduce((x,y)=>x^y,0)
 if(xor===0)continue
 const H=[...F,...F.map(i=>i^xor)].sort((x,y)=>x-y)
 assert.equal(new Set(H).size,8)
 const key=H.join(",");cube.set(key,(cube.get(key)||0)+1)
}
assert.equal(cube.size,30);assert([...cube.values()].every(n=>n===56))
console.log(JSON.stringify({middleEntries:entries,hodgeSigns:flips,planeCount:planes,signIdentities:flatTests,affineCubes:cube.size}))
