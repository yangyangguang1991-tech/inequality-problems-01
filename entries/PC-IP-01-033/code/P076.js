'use strict'
const assert=require('node:assert/strict')
const n=16,N=1<<n,all=N-1
const seq=m=>Array.from({length:m},(_,i)=>i)
const R=seq(n),I=seq(N),pc=[0],xo=[0],lb=i=>i&-i
for(let a=1;a<N;a++){
 pc.push(pc[a^lb(a)]+1)
 xo.push(xo[a^lb(a)]^Math.log2(lb(a)))
}
const elems=a=>R.filter(i=>a>>i&1)
const Q=I.filter(a=>pc[a]===4),H=I.filter(a=>pc[a]===8),P=I.filter(a=>pc[a]===2)
const A=Q.filter(a=>!xo[a])
const dir=a=>elems(a).reduce((s,i)=>s|(1<<(i^Math.log2(lb(a)))),0)
const groups=[...new Set(A.map(dir))].map(d=>A.filter(a=>dir(a)===d))
const add=([a,b],[x,y])=>[a+x,b+y],sub=([a,b],[x,y])=>[a-x,b-y]
const mul=([a,b],[x,y])=>[a*x-b*y,a*y+b*x]
const norm=([a,b])=>a*a+b*b
const conj=([a,b])=>[a,-b],zero=[0n,0n],unit=[1n,0n]
const rot=[[1n,0n],[0n,1n],[-1n,0n],[0n,-1n]]
const gates=[1,2,4,8,3,12].flatMap((h,k)=>R.filter(i=>i<(i^h)).map(i=>{
 const j=i^h
 return [i,j,rot[((i+3)*(i+7*k+4)+(i>>1)+(k^i))%4],rot[(i*j+k+(j>>2))%4]]
}))
const M=R.map(i=>R.map(j=>i===j?unit:zero))
const f=Array(N).fill(zero)
for(const z of R.slice(1)){
 const t=R.reduce((s,i)=>s+((pc[i&z]&1)<<i),0)
 f[t]=f[all^t]=unit
}
for(const [i,j,p,q] of gates){
 // On one-particle rows apply [[p,q],[p,-q]].  On a wedge use the induced basis change.
 for(const a of R){
  const x=mul(p,M[i][a]),y=mul(q,M[j][a])
  M[i][a]=add(x,y);M[j][a]=sub(x,y)
 }
 const u=1<<i,v=1<<j,between=v-2*u
 for(const t of H)if(t&u){
  if(t&v){f[t]=mul(mul(p,q),mul([-2n,0n],f[t]));continue}
  const s=t^u^v,neg=pc[t&between]&1,x=mul(p,f[t]),y=mul(q,f[s])
  f[t]=neg?sub(x,y):add(x,y)
  f[s]=neg?sub(zero,add(x,y)):sub(x,y)
 }
}
const scale=64n
for(const i of R)for(const j of R)
 assert.deepEqual(R.reduce((a,k)=>add(a,mul(M[i][k],conj(M[j][k]))),zero),i===j?[scale,0n]:zero)
const mass=32n*scale**8n
const prob=f.map(norm)
prob[0]=prob[all]=scale**8n
const obs=prob.slice()
for(let b=1;b<N;b*=2)for(const i of I)if(!(i&b)){
 const x=obs[i],y=obs[i+b];obs[i]=x+y;obs[i+b]=x-y
}
assert.equal(obs[0],mass)
for(const t of P)assert.equal(obs[t],0n)
const memo=new Map()
function det(a,b){
 if(!a)return unit
 const key=a*N+b
 if(memo.has(key))return memo.get(key)
 const i=Math.log2(lb(a))
 let out=zero,neg=false
 for(let t=b;t;t^=lb(t)){
  const j=Math.log2(lb(t))
  const v=mul(M[i][j],det(a^lb(a),b^lb(t)))
  out=neg?sub(out,v):add(out,v)
  neg=!neg
 }
 if(pc[a]<4)memo.set(key,out)
 return out
}
let above=0,below=0
for(const q of Q){
 let val=0n,diag=0n
 for(const g of groups){
  let row=zero
  for(const a of g){const t=det(q,a);row=add(row,t);diag+=norm(t)}
  val+=norm(row)
 }
 assert.equal(obs[q],32n*scale**4n*val)
 if(val>diag)above++;if(val<diag)below++
}
assert(above>0&&below>0)
let tests=0,equalities=0
for(const pair of P){
 const S=all^pair,d=Array(N).fill(0n)
 for(const b of P)if(!(pair&b))d[b]=obs[pair|b]
 for(const i of elems(S)){
  const e=1<<i
  for(let t=S;t;t=(t-1)&S)if(t&e)d[t]+=d[t^e]
 }
 for(let t=S;;t=(t-1)&S){
  const u=mass*BigInt(pc[t]>>1)
  assert(d[t]<=u)
  tests++;if(d[t]===u)equalities++
  if(!t)break
 }
}
console.log(JSON.stringify({matrixEntries:256,words:prob.filter(x=>x>0n).length,pairMoments:P.length,fourthMoments:Q.length,minors:A.length*Q.length,above,below,tests,equalities}))
