'use strict'
const assert=require('node:assert/strict')
const E=[0,1,2,3,4],pairs=E.flatMap(i=>E.filter(j=>j>i).map(j=>[i,j]))
const vars=pairs.flatMap(a=>pairs.map(b=>[a,b]))
const rows=E.flatMap(i=>pairs.map(b=>[i,b]))
function sign(arr){
 let s=1
 for(let i=0;i<arr.length;i++)for(let j=0;j<i;j++){
  if(arr[i]===arr[j])return 0
  if(arr[i]<arr[j])s=-s
 }
 return s
}
function entry([i,B],[P,Q]){
 // L_{i,B} = sum_p C_{pi,pB}, with C_0 indexed by P,Q.
 if(!P.includes(i))return 0
 const p=P[0]+P[1]-i
 return sign([p,i])*sign([p,...B,...Q])
}
const M=rows.map(r=>vars.map(v=>entry(r,v)))
const Z=E.map(j=>vars.map(([P,Q])=>sign([...P,...Q,j])))
let checks=0
for(const [i,[P,Q]] of vars.entries())for(const [j,[S,T]] of vars.entries()){
 const gram=A=>A.reduce((z,r)=>z+r[i]*r[j],0)
 assert.equal(gram(M),Number(i===j)-Number(P===T&&Q===S)+gram(Z))
 checks++
}
assert.equal(checks,10000)
console.log(JSON.stringify({variables:vars.length,contractions:rows.length,remainder:Z.length,checks}))
