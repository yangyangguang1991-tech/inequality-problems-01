"use strict"
const assert=require("node:assert/strict")
const rows=["000000","001122","010221","012012","022101","021210"].map(r=>[...r].map(Number))
const ids=[0,1,2,3,4,5],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>j!==i)).map(t=>[x,...t])):[[]]
const bits=m=>{let n=0;while(m){m&=m-1;n++}return n},idx=m=>ids.filter(i=>m&(1<<i))
const allPerm=Array.from({length:7},(_,k)=>perm(ids.slice(0,k)).map(p=>{
  let sign=1;for(let i=0;i<k;i++)for(let j=0;j<i;j++)if(p[j]>p[i])sign=-sign
  return [p,sign]
}))
for(const i of ids)for(const j of ids)if(i!==j){const count=[0,0,0];for(const k of ids)count[(rows[i][k]-rows[j][k]+3)%3]++;assert.deepEqual(count,[2,2,2])}
function nonzero(I,J){
  const i=idx(I),j=idx(J);assert.equal(i.length,j.length)
  const c=[0,0,0]
  for(const [p,sign] of allPerm[i.length]){
    let exponent=0;for(let t=0;t<i.length;t++)exponent+=rows[i[t]][j[p[t]]]
    c[exponent%3]+=sign
  }
  return c[0]!==c[1]||c[0]!==c[2]
}
const bases=new Set()
for(let m=0;m<4096;m++)if(bits(m)===6&&nonzero(63^(m&63),m>>6))bases.add(m)
const outside=new Set()
for(let m=0;m<4096;m++)if(bits(m)===5){
  let mask=0;for(let k=0;k<12;k++)if(!(m&1<<k)&&bases.has(m|1<<k))mask|=1<<k
  if(mask)outside.add(mask)
}
const tests=[...outside],edges=ids.flatMap(i=>ids.map(j=>(1<<i)|(1<<(6+j))))
const wins=(edge,mask)=>(mask&edge)===edge
const hist=new Map();let seven
for(const [p] of allPerm[6]){
  const matching=ids.map(i=>edges[6*i+p[i]])
  const misses=tests.filter(t=>!matching.some(e=>wins(e,t)))
  assert(misses.length>0)
  let n=0;for(const i of ids)for(const j of ids)if(i<j&&!nonzero((1<<i)|(1<<j),(1<<p[i])|(1<<p[j])))n++
  hist.set(n,1+(hist.get(n)||0))
  if(seven)continue
  const extra=edges.find(e=>misses.every(t=>wins(e,t)))
  if(extra)seven=[...matching,extra]
}
assert.equal(hist.get(1),360);assert.equal(hist.get(5),360);assert.equal(seven,undefined)
let eight
for(const [p] of allPerm[6]){
  const graph=ids.map(i=>edges[6*i+p[i]]),miss=tests.filter(t=>!graph.some(e=>wins(e,t)))
  for(const e of edges){
    const left=miss.filter(t=>!wins(e,t))
    const f=edges.find(edge=>left.every(t=>wins(edge,t)))
    if(f){eight=[...graph,e,f];break}
  }
  if(eight)break
}
assert(eight&&new Set(eight).size===8&&tests.every(t=>eight.some(e=>wins(e,t))))
const bySize=Array.from({length:7},(_,k)=>{
 let zero=0;for(let i=0;i<64;i++)if(bits(i)===k)for(let j=0;j<64;j++)if(bits(j)===k&&!nonzero(i,j))zero++
 return zero
})
assert.deepEqual(bySize,[0,0,45,0,45,0,0]);assert.equal(tests.length,342);assert.equal(bases.size,834)
console.log(JSON.stringify({bases:bases.size,hyperplanes:outside.size,singularByOrder:bySize,oneCollision:hist.get(1),fiveCollisions:hist.get(5),eight:eight.map(e=>[idx(e&63)[0],idx(e>>6)[0]])}))
