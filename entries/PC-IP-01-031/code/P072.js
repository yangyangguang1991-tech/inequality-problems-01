'use strict'
const assert=require('node:assert/strict')
const R=Array.from({length:8},(_,i)=>i)
const I=Array.from({length:256},(_,i)=>i)
const labels=m=>R.filter(i=>m&(1<<i)),pc=i=>labels(i).length
const sign=(i,j)=>pc(i&j)%2?-1n:1n
const add=([x,y],[a,b])=>[x+a,y+b]
const mul=([x,y],[a,b])=>[x*a-y*b,x*b+y*a]
const scale=([x,y],t)=>[x*t,y*t]
const norm=([x,y])=>x*x+y*y
const phase=[[1n,0n],[1n,0n],[0n,1n],[1n,0n],[0n,-1n],[0n,1n],[-1n,0n],[1n,0n]]
const A=R.map(i=>R.map(j=>R.reduce((s,k)=>add(s,scale(phase[k],sign(i,k)*sign(k,j))),[0n,0n])))
for(const i of R)for(const j of R){
 const dot=R.reduce((s,k)=>add(s,mul(A[i][k],[A[j][k][0],-A[j][k][1]])),[0n,0n])
 assert.deepEqual(dot,[i===j?64n:0n,0n])
}
const memo=new Map()
function det(a,b){
 if(a===0)return [1n,0n]
 const key=(a<<8)|b
 if(!memo.has(key)){
  const i=labels(a)[0]
  let s=[0n,0n],t=1n
  for(const j of labels(b)){
   s=add(s,scale(mul(A[i][j],det(a^(1<<i),b^(1<<j))),t));t=-t
  }
  memo.set(key,s)
 }
 return memo.get(key)
}
const w=(a,b)=>norm(det(a,b))*64n**BigInt(8-pc(a))
const F=a=>labels(a).reduce((s,i)=>s^i,0)===0
const T=z=>R.reduce((t,i)=>t+(sign(z,i)<0n?1<<i:0),0)
const joint=I.map(j=>R.reduce((s,z)=>s+(pc(T(z))===pc(j)?w(T(z),j):0n),0n))
const mass=8n*64n**8n
assert.equal(joint.reduce((s,x)=>s+x,0n),mass)
const p=I.map(b=>{
 const a=I.reduce((s,j)=>s+sign(j,b)*joint[j],0n)
 const b0=8n*I.reduce((s,i)=>s+(F(i)&&pc(i)===pc(b)?w(i,b):0n),0n)
 assert.equal(a,b0)
 return a
})
let tests=0
for(const pair of I)if(pc(pair)===2)for(const rest of I)if(!(pair&rest)){
 let val=0n
 for(const i of I)if(pc(i)===2 && (i&rest)===i)val+=p[i|pair]
 assert(val<=mass*BigInt(Math.floor(pc(rest)/2)))
 tests++
}
console.log(JSON.stringify({unitaryEntries:64,moments:p.length,tests,nonzeroSigns:joint.filter(y=>y>0n).length}))
