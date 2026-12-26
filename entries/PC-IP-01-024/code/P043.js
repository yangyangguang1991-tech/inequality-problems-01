"use strict"
const assert = require("node:assert/strict")
const indices = n => Array.from({length:n},(_,i)=>i)
const comb = (a,k) => k===0 ? [[]] : a.flatMap((v,i)=>comb(a.slice(i+1),k-1).map(t=>[v,...t]))
const gcd = (a,b) => b ? gcd(b,a%b) : Math.abs(a)
function prim(a){
  const v=a.find(x=>x!==0)
  return v===undefined ? a : a.map(x=>x/((v<0?-1:1)*a.reduce(gcd,0)))
}
function det(a){
  if(!a.length)return 1
  return a[0].reduce((s,v,j)=>s+(j%2?-1:1)*v*det(a.slice(1).map(r=>r.filter((_,i)=>i!==j))),0)
}
const dot=(r,v)=>r.reduce((s,x,i)=>s+x*v[i],0)
const covers={
  5:[[3,3],[2,2],[1,1],[0,4],[4,1],[1,5]],
  6:[[0,0],[0,2],[1,0],[2,2],[2,4],[3,3],[4,1],[5,5]]
}
const result=[]
for(const dim of [5,6]){
  const ix=indices(dim), a=ix.map(i=>ix.map(j=>Number(i===j)))
  const b=indices(6).map(i=>ix.map(j=>1-3*Number(i===j)))
  const normals=new Map()
  for(const vs of comb([...a,...b],dim-1)){
    const v=prim(ix.map(j=>(j%2?-1:1)*det(vs.map(r=>r.filter((_,i)=>i!==j)))))
    if(v.some(x=>x))normals.set(v.join(","),v)
  }
  for(const x of normals.values())assert(covers[dim].some(([i,j])=>dot(x,a[i])&&dot(x,b[j])))
  assert.equal(normals.size,dim===5?50:107)
  result.push({dimension:dim,hyperplanes:normals.size,messages:covers[dim].length})
}
const groups = [[1,[4,8,12]],[2,[0,7,8,9]],[3,[6,8,10]],[5,[0,10,11,12]],
                [7,[6,9,12]],[8,[0]],[9,[4,10]],[11,[0,4,6]]]
let best=0,encodings=0
const message=Array(13).fill(0)
function enumerate(i,largest){
  if(i===message.length){
    const lost=groups.filter(([c,leaves])=>leaves.some(j=>message[c]===message[j])).length
    best=Math.max(best,31-lost);encodings++
    return
  }
  for(let m=0;m<=Math.min(largest+1,2);m++){
    message[i]=m;enumerate(i+1,Math.max(m,largest))
  }
}
enumerate(0,-1);assert.equal(best,30)
function graph6(s){
  const n=s.charCodeAt(0)-63, edges=[]
  const bits=[...s.slice(1)].flatMap(c=>(c.charCodeAt(0)-63).toString(2).padStart(6,"0").split("").map(Number))
  let k=0
  for(let j=1;j<n;j++)for(let i=0;i<j;i++)if(bits[k++])edges.push([i,j])
  return edges
}
const H=Array(12).fill(0)
function add(i,j){H[i]|=1<<j;H[j]|=1<<i}
for(let i=0;i<6;i++){
  add(i,(i+1)%6);add(i,6+i);add((i+1)%6,6+i)
  if(i<3)add(6+i,9+i)
}
const databaseMatches=[
  ["IgMW@VACg",[8,2,1,5,0,11,9,6,3,4]],
  ["K_CcSL_SHTAi",[6,9,10,8,11,7,0,1,4,3,5,2]]
]
for(const [code,map] of databaseMatches){
  const e=graph6(code)
  assert.equal(new Set(map).size,code.charCodeAt(0)-63)
  assert(e.every(([i,j])=>H[map[i]]&(1<<map[j])))
  if(map.length===12)assert.equal(e.length,21)
}
const edges=groups.flatMap(([c,leaves])=>leaves.map(j=>[c,j]))
const centeredCovers=[]
for(let mask=0;mask<(1<<13);mask++){
  const set=indices(13).filter(i=>mask&(1<<i))
  if(set.length!==8 || edges.some(e=>!e.some(i=>set.includes(i))))continue
  const both=edges.filter(e=>e.every(i=>set.includes(i))).length
  assert.equal(both,7);centeredCovers.push(set)
}
assert.deepEqual(centeredCovers,[[0,1,2,3,5,7,9,11],[0,1,3,5,7,8,9,11],[1,2,3,5,7,8,9,11]])
console.log(JSON.stringify({reflection:result,classicalScore:best,encodings,covers:centeredCovers.length,assignments:centeredCovers.length*128,archivalMaps:databaseMatches.length}))
