'use strict'
const fs=require('node:fs'),assert=require('node:assert/strict')
const filename=process.argv[2]||'duals-fourfold.json'
const proofs=JSON.parse(fs.readFileSync(filename,'utf8'))
const I=Array.from({length:16},(_,i)=>i),U=[1,2,4,8],pc=i=>U.filter(b=>i&b).length
const m=I.map(i=>+(i!==0&&i!==15))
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
for(const u of U)for(const v of [u,15^u]){
 const N=[...U.map(b=>v^b),...I.filter(i=>pc(i)===pc(v)&&i!==v)]
 assert.equal(new Set(N).size,7)
 for(const i of I)add([...N.map(j=>[d[i][j],1]),[i,-1],[d[v][v],4]],4)
 add([...N.flatMap(i=>N.map(j=>[d[i][j],1])),...N.map(i=>[i,-1]),[d[v][v],8]],8)
 if(pc(v)===3)for(const j of N)if(pc(j)===2)add([[j,1],[d[v][v],3]],4)
}
assert.equal(rows.length,574)
const gcd=(a,b)=>b?gcd(b,a%b):a
function polyProduct(lines){
 let cur=new Map([[0,1n]])
 for(const l of lines){
  const next=new Map()
  for(const [a,x] of cur)for(const [k,t] of l.entries())if(t){
   const b=a+9**k
   next.set(b,(next.get(b)||0n)+x*BigInt(t))
  }
  cur=next
 }
 return cur
}
const column=(v,j)=>v.map(r=>r[j])
function collect(v,lin,keep,size){
 const out=new Map()
 for(const i of I)for(const j of I)if(i<=j){
  const poly=polyProduct([i,j].flatMap(k=>U.map(b=>lin(k^v,b))))
  for(const [key,x] of poly){
   if(!out.has(key))out.set(key,Array(153).fill(0n))
   const a=out.get(key)
   a[d[i][j]]+=(i===j?4n:8n)*x
   if(i===j){a[i]=3n*x;a[152]+=7n*BigInt(m[i])*x}
   if(!i&&j===15)a[152]+=56n*x
  }
 }
 assert.equal(out.size,size)
 const targets=[]
 for(const [code,c] of out)if(keep(k=>Math.floor(code/9**k)%9)){
  const div=c.reduce(gcd,0n)
  assert(div>0n)
  targets.push(c.map(x=>x/div).join())
 }
 return targets
}
function simple(v,l,r){
 const b0=v===1?1:8
 return collect(v,(k,b)=>b===b0?(k&b?[0,1,0,0]:[1,1,0,0]):(k&b?[0,0,l,r]:[0,0,4,4]),
  e=>e(0)>0&&(r<4||e(2)>0),21)
}
function prism(v,j,n,m){
 const ray=(i,x)=>{
  const t=Array(3-i).fill(n).concat(Array(i).fill(m))
  return [...(v===1?[x*m,...t]:[...t,x*m]),4*m]
 }
 const V=[[0,0,0,0,1]]
 for(let i=1;i<=j;i++)V.push(ray(i,1))
 for(let i=j;i<=3;i++)V.push(ray(i,2))
 return collect(v,(k,b)=>column(V,(k&b)?U.indexOf(b):4),()=>true,495)
}
function verify(bank,goals){
 const keys=new Set(goals)
 assert.equal(keys.size,bank.length)
 let strict=0,den=0n
 for(const [c,K,Y] of bank){
  assert(c.length===153&&c.every(Number.isSafeInteger)&&keys.delete(c.join()))
  assert(/^[1-9][0-9]*$/.test(K))
  const L=BigInt(K)
  if(L>den)den=L
  let rhs=0n
  const sums=Array(152).fill(0n)
  for(const [i,t] of Y){
   assert(Number.isInteger(i)&&i>=0&&i<rows.length&&/^[0-9]+$/.test(t))
   const y=BigInt(t)
   rhs+=y*rows[i].rhs
   for(const [j,w] of rows[i].a)sums[j]+=w*y
  }
  for(let j=0;j<152;j++)assert(sums[j]>=L*BigInt(c[j]))
  assert(rhs<=L*BigInt(c[152]))
  if(rhs<L*BigInt(c[152]))strict++
 }
 assert.equal(keys.size,0)
 return {positions:goals.length,certificates:bank.length,checks:153*bank.length,maxDen:String(den),strict}
}
assert.deepEqual(proofs.map(b=>b[0]),[1,7])
const report=[]
for(const [v,short,wide] of proofs){
 const left=[[0,1],[1,2],[2,4]].flatMap(([a,b])=>simple(v,a,b))
 const right=[1,2,3].flatMap(j=>prism(v,j,1,2))
 report.push({v,equal:verify(short,left),prism:verify(wide,right)})
}
console.log(JSON.stringify({rows:rows.length,report}))
