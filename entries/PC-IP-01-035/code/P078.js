'use strict'
const assert=require('node:assert/strict')
const core=[0,1,2,3,4,5,6,7]
const outside=Array.from({length:56},(_,i)=>i+8)
const cases=new Map()
let tested=0
function visit(U){
 const B=core.concat(U)
 const Q=new Set(U.map(x=>x>>3))
 const X=U.reduce((s,i)=>s^(i>>3),0)
 const a=U.length,q=Q.size,dep=q===3&&X===0
 const label=a+'-'+q+(q===3?(dep?'-dependent':'-independent'):'')
 const planes=[],hits=[0,0,0,0,0]
 for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++)
  for(let k=j+1;k<B.length;k++){
   const z=B[i]^B[j]^B[k]
   if(z<=B[k]||!B.includes(z))continue
   const L=[B[i],B[j],B[k],z]
   let mask=0
   for(const x of L)mask|=1<<B.indexOf(x)
   hits[L.filter(x=>x>=8).length]++
   planes.push(mask)
  }
 assert.deepEqual(hits,[14,0,q===1?2*a*(a-1):q===2&&a===3?4:0,+dep,0])
 if(q===2&&a===3){
  const lone=U.find(x=>U.filter(y=>(x>>3)===(y>>3)).length===1)
  assert(planes.every(t=>!(t>>B.indexOf(lone)&1)))
 }
 if(!cases.has(label))cases.set(label,{label,hits,count:0})
 const r=cases.get(label);r.count++;tested++
 if(U.length<3)for(const x of outside)if(!U.length||x>U.at(-1))visit([...U,x])
}
visit([])
assert.equal(tested,29317)
assert.equal(cases.size,8)
console.log(JSON.stringify({tested,cases:[...cases.values()]}))
