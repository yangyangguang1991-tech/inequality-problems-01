"use strict"
const assert=require("node:assert/strict")
const choose=(a,n)=>n===0?[[]]:a.flatMap((x,i)=>choose(a.slice(i+1),n-1).map(t=>[x,...t]))
function permutations(t){return t.length===0?[[]]:t.flatMap((x,i)=>i&&x===t[i-1]?[]:permutations(t.filter((_,j)=>j!==i)).map(v=>[x,...v]))}
const S=[0,1,2,3,4,5,6],A=choose(S,4)
const data=[
 [[0,1,6,6],[[0,1]],false],
 [[0,2,5,6],[[0,1],[0,2]],true],
 [[0,2,6,6],[[0,1],[0,2]],false],
 [[1,1,6,6],[[0,1]],false],
 [[1,2,6,6],[[0,1],[0,1],[0,2],[1,2]],false]
]
const subset=(a,b)=>a.every(i=>b.includes(i))
for(const [key,pairs,extra] of data){
 let target=0
 for(const a of A){
   const value=permutations(key).filter(seq=>seq.every((x,i)=>a[i]<=x)).length
   const count=pairs.filter(p=>subset(p,a)).length
   assert.equal(value,count*(1+Number(extra&&!a.includes(6))))
   if(a.reduce((b,x)=>b^x,0)===0)target+=value
 }
 assert.equal(target,2*pairs.length+(extra?3:0))
}
for(const a of choose(S.slice(0,6),4)){
 const lhs=Number(subset([0,1],a))+Number(subset([0,2],a))
 const rhs=Number(a.includes(0))+Number(subset([0,1,2],a))
 assert(lhs<=rhs)
}
const G=choose([...S,7],3),F=choose([...S,7],4)
for(const p of choose([0,1,2],2)){
 for(const a of F){
  let lhs=Number(subset(p,a)&&!a.includes(7))
  let rhs=0
  for(const t of G)if(subset(p,t)&&subset(t,a))rhs+=t.includes(7)?-0.5:0.5
  assert.equal(lhs,rhs)
 }
 for(const u of [0,1,2])for(const v of [0,1,2])if(u<=v){
   const count=data.filter(([key])=>key.join(",")===[u,v,6,6].join(",")).reduce((n,[,pairs])=>n+pairs.filter(w=>w.join(",")===p.join(",")).length,0)
   const desired=Number(u>=p[0]&&v>=p[1])+Number(u!==v&&v>=p[0]&&u>=p[1])
   assert(count<=desired)
 }
}
const masks=[0,1,2,3]
const neighbors=[[0,1],[0,2],[3,1],[3,2]]
let vertices=0
for(let t=0;t<16;t++){
 const active=masks.filter(i=>t&(1<<i))
 if(neighbors.some(([i,j])=>active.includes(i)&&active.includes(j)))continue
 assert(active.length<2||(active.length===2&&active[0]+active[1]===3))
 vertices++
}
assert.equal(vertices,7)
console.log(JSON.stringify({exceptionalKeys:data.length,columns:A.length,independentSets:vertices}))
