"use strict"
const assert=require("node:assert/strict")
// (a,b) denotes a+b*phi. All support denominators in each test agree.
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]]
const sub=(x,y)=>[x[0]-y[0],x[1]-y[1]]
const scale=(x,k)=>[k*x[0],k*x[1]]
const timesPhi=([a,b])=>[b,a+b]
const T=([a,b])=>[b-a-1n,a+1n]
const one=[1n,0n], phi=[0n,1n]
function sign([a,b]){
  const c=2n*a+b
  if(b===0n)return Math.sign(Number(c))
  if(c===0n || (c>0n)===(b>0n))return b>0n?1:-1
  const comparison=c*c-5n*b*b
  if(comparison===0n)return 0
  return (comparison>0n)===(c>0n)?1:-1
}
const first=T(one), reward=T(T(T(first)))
assert.deepEqual(timesPhi(reward),scale(first,2n))
const den=1n<<48n
let tested=0, triples=0
for(let m=1;m<=18;m++){
  const base=[one,first]
  if(m>=2)base.push(reward)
  while(base.length<m+1)base.push(T(base[base.length-1]))
  const x=base.map(a=>sub(scale(a,den+1n),one))
  assert(sign(sub(scale(phi,den),x[x.length-1]))>0)
  const mass=base.map((_,j)=>j===0?11n:j===1?7n:BigInt(j+3))
  const upper=mass.slice(1).reduce((a,b)=>a+b,0n), p=mass[0], q=mass[1]
  const squares=mass.slice(1).reduce((a,b)=>a+b*b,0n)
  let wins=0n
  for(let i=0;i<x.length;i++)for(let j=0;j<x.length;j++)for(let k=0;k<x.length;k++){
    const actual=sign(sub(timesPhi(x[i]),add(x[j],x[k])))>0
    const prediction=(i>0 && j===0 && k===0) ||
       (j===0 && k>0 && i>k) || (k===0 && j>0 && i>j) ||
       (i>=2 && j===1 && k===1)
    assert.equal(actual,prediction)
    if(actual)wins+=mass[i]*mass[j]*mass[k]
    triples++
  }
  assert.equal(wins,p*p*upper+p*(upper*upper-squares)+q*q*(upper-q))
  tested++
}
console.log(JSON.stringify({supportSizes:tested,orderedTriples:triples}))
