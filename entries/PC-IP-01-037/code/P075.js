'use strict'
const assert=require('node:assert/strict')
const n=16,N=1<<n,all=N-1
const seq=m=>Array.from({length:m},(_,i)=>i)
const R=seq(n),I=seq(N),pc=[0],xo=[0],lsb=a=>a&-a
for(let a=1;a<N;a++){
 const t=Math.log2(lsb(a))
 pc.push(pc[a^lsb(a)]+1)
 xo.push(xo[a^lsb(a)]^t)
}
const elems=a=>R.filter(i=>a>>i&1)
const parity=(a,b)=>pc[a&b]&1
const eps=(a,b)=>elems(a).reduce((s,i)=>parity(b,(1<<i)-1)?-s:s,1)
const C=seq(16).flatMap(z=>{
 const a=R.reduce((s,i)=>s+(parity(z,i)<<i),0)
 return [a,all^a]
})
assert.equal(new Set(C).size,32)
const H=C.filter(t=>pc[t]===8),Q=I.filter(t=>pc[t]===4)
const A=Q.filter(t=>xo[t]===0)
const dir=a=>elems(a).reduce((s,i)=>s|(1<<(i^Math.log2(lsb(a)))),0)
const groups=[...new Set(A.map(dir))].map(d=>A.filter(a=>dir(a)===d))
assert(groups.length===35&&groups.every(g=>g.length===4))
for(const h of H)for(const k of H)assert.equal(eps(h,k),1)
let zeros=0,ones=0
for(const a of I)if(pc[a]<=4){
 const v=C.reduce((s,t)=>s+(parity(a,t)?-1:1),0)
 const b=!a||(pc[a]===4&&xo[a]===0)
 assert.equal(v,b?32:0)
 if(b)ones++;else zeros++
}
const D=new Map()
for(const t of H)for(const u of H)if(pc[t^u]===8){
 const a=t&~u,b=u&~t,e=t&u,key=N*a+b
 const sign=eps(a,e)*eps(b,e)
 assert.equal(sign,1)
 D.set(key,(D.get(key)||0)+sign)
}
for(const a of Q)for(const b of Q)if(a!==b){
 const hit=!xo[a]&&!xo[b]&&dir(a)===dir(b)
 assert.equal(D.get(a*N+b)||0,hit?2:0)
}
assert.equal(D.size,420)
console.log(JSON.stringify({words:C.length,flats:H.length,planes:A.length,directions:groups.length,diagonalZeros:zeros,diagonalOnes:ones,offDiagonalTests:Q.length*(Q.length-1),nonzeroEntries:D.size,orderedContributions:2*D.size}))
