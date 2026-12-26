'use strict'
const assert=require('node:assert/strict')
const list=n=>Array.from({length:n},(_,i)=>i)
const r=list(8),mat=f=>r.map(i=>r.map(j=>BigInt(f(i,j))))
const sum=x=>x.reduce((a,b)=>a+b,0n)
const mul=(X,Y)=>mat((i,j)=>sum(r.map(k=>X[i][k]*Y[k][j])))
const trace=(X,Y)=>sum(r.map(i=>sum(r.map(j=>X[i][j]*Y[j][i]))))
function conv(u,v){
 const a=Array(u.length+v.length-1).fill(0n)
 for(let j=0;j<u.length;j++)for(let k=0;k<v.length;k++)a[j+k]+=u[j]*v[k]
 return a
}
function sign(i){return i===1||i===2||i===4||i===7?-1:1}
// Real Pauli representatives suffice: any fourth power removes the phases.
const P=list(64).map(i=>mat((x,y)=>(x^y)===(i&7)?sign(y&(i>>3)):0))
let terms=0
function fourth(B){
 const PB=P.map(x=>mul(x,B)),all=Array(9).fill(0n)
 for(let i=0;i<64;i++)for(let j=0;j<64;j++){
  const z=[9n*trace(P[i],P[j]),3n*(trace(PB[i],P[j])+trace(P[i],PB[j])),trace(PB[i],PB[j])]
  const a=conv(z,z),b=conv(a,a)
  for(let k=0;k<=8;k++)all[k]+=b[k]
  terms++
 }
 return all
}
const v=mat((i,j)=>i<3&&j<3?1:0),u=mat((i,j)=>i||j?0:3)
const candidate=fourth(v),gap=fourth(u).map((x,i)=>x-candidate[i])
assert(gap.slice(0,4).every(x=>x===0n)&&gap[4]>0n)
console.log(JSON.stringify({terms,gap:gap.map(String)}))
