'use strict'
const fs=require('node:fs'),assert=require('node:assert/strict')
const filename=process.argv[2]||'duals-paired.json'
const proofs=JSON.parse(fs.readFileSync(filename,'utf8'))
const I=Array.from({length:16},(_,i)=>i),U=[1,2,4,8],pc=i=>U.filter(b=>i&b).length
const m=I.map(i=>[1,0,2,0,1][pc(i)])
const d=I.map(()=>I.slice()),rows=[]
let width=16
for(const i of I)for(const j of I)if(i<=j)d[i][j]=d[j][i]=width++
assert.equal(width,152)
function add(terms,rhs=0){
 const a=Array(width).fill(0)
 for(const [j,c] of terms)a[j]+=c
 rows.push({a:a.flatMap((x,j)=>x?[[j,BigInt(x)]]:[]),rhs:BigInt(rhs)})
}
for(const i of I){
 for(const u of U)for(const z of [0,u])
  add([[i,-1],...I.filter(j=>(j&u)===z).map(j=>[d[i][j],1])])
 const p=pc(i)
 if(p<4)add([[i,4-p],...U.filter(u=>!(i&u)).map(u=>[i|u,1])],[4,6,4,1][p])
 if(p>0)add([[i,p],...U.filter(u=>u&i).map(u=>[i^u,1])],[0,1,4,6,4][p])
 if(p===2)for(const b of U)if(i&b)add([[i,1],[b,1]],2)
}
assert.equal(rows.length,170)
for(const a of U){
 const V=I.filter(i=>!(i&a)),B=U.filter(x=>x!==a)
 const w=(i,t=1)=>[[i,t],[i+a,t]]
 const D=(i,j,t=1)=>[i,i+a].flatMap(k=>[j,j+a].map(l=>[d[k][l],t]))
 for(const i of V)for(const v of [0,15^a])
  add([...B.flatMap(b=>D(i,v^b)),...w(i,-1),...D(v,v,4)],4)
 for(const i of B)for(const j of B)if(i!==j){
  add([...w(i),...w(i+j)],4)
  add([...w(i,2),...w(i+j,3)],10)
  if(i<j)add([...w(i+j,3),...D(i+j,i+j,2)],10)
  add([...w(i+j),...D(i+j,i+j),...D(i+j,i)],4)
 }
 for(const v of V)if(pc(v)===2){
  const N=B.map(b=>v^b)
  for(const i of V)add([...N.flatMap(j=>D(i,j)),...w(i,-1),...w(v,4),...D(v,v,4)],16)
  add([...N.flatMap(i=>N.flatMap(j=>D(i,j))),...N.flatMap(i=>w(i,-1)),...w(v,8),...D(v,v,8)],32)
 }
}
assert.equal(rows.length,426)
// A positive semidefinite witness for the insufficiency of these rows.
const y=Array(width).fill(0n),L=6050n
y[5]=7260n;y[7]=6050n;y[13]=3630n
for(const i of [5,7,13])for(const j of [5,7,13]){
 const l=i===5?6n:i===7?5n:11n,r=j===5?6n:j===7?5n:11n
 y[d[i][j]]=l*r*[85n,23n,7n][+(i===13)+ +(j===13)]
}
assert(85*7>23*23)
for(const {a,rhs} of rows)assert(a.reduce((s,[j,v])=>s+y[j]*v,0n)<=L*rhs)
const excess=nums=>{
 const Z=I.map(i=>U.reduce((p,b,k)=>p*BigInt(((i^7)&b)?nums[k]:1000),1n))
 const den=L*1000n**8n
 let f=-56n*L*Z[0]*Z[15]
 for(const i of I){
  f+=Z[i]**2n*(3n*y[i]-(i>0&&i<15?7n*L:0n))
  for(const j of I)f+=4n*Z[i]*Z[j]*y[d[i][j]]
 }
 return [f,den]
}
let [a,b]=excess([0,1000,0,400])
assert.equal(a*625n,b*81n)
;[a,b]=excess([1,999,2,400])
assert.equal(a*189062500000000000000n,b*24212198059713005653n)
function orders(v){
 const out=[]
 function walk(o,h,l){
  if(o.length===4){out.push(o);return}
  if(h<pc(v))walk(o.concat(h),h+1,l)
  if(l<4)walk(o.concat(l),h,l+1)
 }
 walk([],0,pc(v));return out
}
function cones(o,v){
 const r=Array.from({length:5},(_,i)=>[...[0,1,2,3].map(j=>+(o.indexOf(j)>=4-i)),1])
 const [O,A,B,C,D]=r,plus=(a,b)=>a.map((x,j)=>x+b[j])
 const H=plus(O,B),K=plus(A,C)
 return v===3?[[O,A,B,K,D],[O,K,H,C,D],[H,K,B,C,D]]:[[O,A,H,C,D],[H,A,B,C,D]]
}
const gcd=(a,b)=>b?gcd(b,a%b):a
function getTargets(V,v){
 // Base-nine exponent digits, from the first ray to the fifth.
 const acc=new Map()
 for(const i of I)for(const j of I)if(i<=j){
  let poly=new Map([[0,1]])
  for(const k of [i,j])for(const [l,u] of U.entries()){
   const t=((k^v)&u)?l:4,next=new Map()
   for(const [code,n] of poly)for(const [q,r] of V.entries())if(r[t]){
    const y=code+9**q
    next.set(y,(next.get(y)||0)+r[t]*n)
   }
   poly=next
  }
  for(const [code,n] of poly){
   if(!acc.has(code))acc.set(code,Array(width+1).fill(0))
   const c=acc.get(code)
   if(i===j){c[i]+=3*n;c[width]+=7*m[i]*n}
   if(i===0&&j===15)c[width]+=56*n
   c[d[i][j]]+=(i===j?4:8)*n
  }
 }
 assert.equal(acc.size,495)
 const result=[]
 for(const [code,c] of acc){
  if(!V.some((r,q)=>Math.max(...r.slice(0,4))<r[4]&&Math.floor(code/9**q)%9))continue
  assert(c.every(Number.isSafeInteger))
  const k=c.reduce(gcd,0)
  assert(k>0)
  result.push(c.map(x=>x/k).join())
 }
 return result
}
assert.deepEqual(proofs.map(([v])=>v),[0,15,3])
const report=[]
for(const [v,bank] of proofs){
 const targets=new Set()
 let positions=0,coneCount=0,maxDen=0,strict=0
 for(const o of orders(v))for(const V of cones(o,v)){
  const ts=getTargets(V,v)
  positions+=ts.length;coneCount++
  for(const key of ts)targets.add(key)
 }
 assert.equal(bank.length,targets.size)
 for(const [c,D,Y] of bank){
  assert(c.every(Number.isSafeInteger)&&c.length===width+1&&targets.delete(c.join()))
  assert(Number.isSafeInteger(D)&&D>0)
  maxDen=Math.max(maxDen,D)
  const left=Array(width).fill(0n)
  let rhs=0n
  for(const [k,t] of Y){
   assert(Number.isSafeInteger(k)&&Number.isSafeInteger(t)&&t>=0)
   for(const [j,x] of rows[k].a)left[j]+=x*BigInt(t)
   rhs+=rows[k].rhs*BigInt(t)
  }
  for(let j=0;j<width;j++)assert(left[j]>=BigInt(D)*BigInt(c[j]))
  assert(rhs<=BigInt(D)*BigInt(c[width]))
  if(rhs<BigInt(D)*BigInt(c[width]))strict++
 }
 assert.equal(targets.size,0)
 report.push({v,cones:coneCount,positions,certificates:bank.length,checks:bank.length*153,maxDen,strict})
}
console.log(JSON.stringify({rows:rows.length,report,witness:'81/625'}))
