'use strict'
const assert=require('node:assert/strict')
// Homogenize x_i*x_j to degree six on four generators.
function expand(V){
 const masks=Array.from({length:8},(_,i)=>i),bits=[1,2,4],res={}
 for(const i of masks)for(const j of masks){
  let terms={'':1}
  for(const b of bits)for(const a of [i,j]){
   const next={}
   for(const [s,v] of Object.entries(terms))for(const [k,w] of V.entries()){
    const z=(b&a)?w[bits.indexOf(b)]:w[3]
    if(!z)continue
    const key=(s+k).split('').sort().join('')
    next[key]=(next[key]||0)+z*v
   }
   terms=next
  }
  for(const [key,z] of Object.entries(terms)){
   if(!res[key])res[key]=masks.map(()=>masks.map(()=>0))
   res[key][i][j]=z
  }
 }
 return res
}
function system(x,m,nEnd){
 const I=Array.from({length:8},(_,i)=>i),A=[],b=[],u=[1,2,4],p=i=>u.filter(j=>i&j).length
 const d=I.map(()=>I.map(()=>0))
 let k=8
 for(const i of I)for(const j of I)if(i<=j)d[i][j]=d[j][i]=k++
 function add(terms,t=0){
  const a=Array(k).fill(0)
  for(const [i,s] of terms)a[i]+=s
  A.push(a);b.push(t)
 }
 for(const i of I){
  for(const z of u)for(const bit of [0,1])
   add([...I.filter(j=>!!(z&j)===!!bit).map(j=>[d[i][j],1]),[i,-1]])
  add([[i,4-p(i)],...u.filter(j=>!(i&j)).map(j=>[j|i,1])],[10,10,5,1][p(i)])
  add([[i,1+p(i)],...u.filter(j=>i&j).map(j=>[i^j,1])],[1,5,10,10][p(i)])
 }
 for(const i of I)for(const v of [0,7])
  add([[i,-1],...u.map(j=>[d[i][v^j],1]),[d[v][v],4]],4)
 for(const i of u)add([[i,1]],2)
 for(const i of u)for(const j of u)if(i!==j)add([[i,1],[i|j,1]],4)
 for(const i of [3,5,6]){
  add([[i,3],[d[i][i],2]],10)
 }
 for (const i of u)for(const j of u)if(i!==j)add([[i,2],[i|j,3]],10)
 const N=[1,2,7]
 for(const i of I)add([[i,-1],...N.map(j=>[d[i][j],1]),[3,4],[d[3][3],4]],16)
 add([...N.map(i=>[i,-1]),...N.flatMap(i=>N.map(j=>[d[i][j],1])),[3,8],[d[3][3],8]],32)
 for(const i of [1,2])add([[d[3][i],1],[d[3][3],1],[3,1]],4)
 const h=192-24*(m+nEnd),g=128-8*(m+nEnd)
 add([[d[3][3],64],[3,h]],128+2*h-3*m*nEnd)
 add([[d[3][7],8],[7,m-8]])
 add([[d[3][3],64],[d[3][7],128],[d[7][7],64],[3,g]],192+2*g-m*nEnd)
 assert(A.length===112)
 x=I.map(i=>I.map(j=>x[i^3][j^3]))
 const c=Array(k).fill(0),M=[1,2,2,2,2,2,2,1]
 for(const i of I){
  c[i]=3*x[i][i]
  for(const j of I)c[d[i][j]]+=4*x[i][j]
 }
 const t=7*I.reduce((s,i)=>s+x[i][i]*M[i],0)+56*x[0][7]
 return {A,b,c,t}
}
// Fraction-free tableau with one common positive divisor.
function dual(A,b,c){
 const n=c.length,m=A.length
 const rows=A.map((r,i)=>[...r,...b.map((_,j)=>+(i===j)),b[i]].map(BigInt))
 const row=c.map(x=>-x).concat(Array(m+1).fill(0)).map(BigInt)
 let D=1n
 for(let z=0;z<2000;z++){
  let j=-1
  for(let u=0;u<n+m;u++)if(row[u]<0n&&(j<0||row[u]<row[j]))j=u
  if(j<0)return {y:row.slice(n,n+m),D}
  let p=-1
  for(let k=0;k<m;k++){
   if(rows[k][j]<=0n)continue
   if(p<0){p=k;continue}
   for(let l=n-1;l<n+m;l++){
    const idx=l===n-1?n+m:l
    const z=rows[k][idx]*rows[p][j]-rows[p][idx]*rows[k][j]
    if(z<0n)p=k
    if(z!==0n)break
   }
  }
  assert(p>=0)
  const a=rows[p][j]
  for(const r of [...rows,row]){
   if(r===rows[p])continue
   const v=r[j]
   if(!v&&D===a)continue
   for(let i=0;i<r.length;i++){
    if(!r[i]&&(!v||!rows[p][i]))continue
    const s=a*r[i]-v*rows[p][i]
    assert(s%D===0n)
    r[i]=s/D
   }
  }
  D=a
 }
 throw Error('no dual')
}

// Check each interval even when another interval has supplied a working dual.
const out=[[0,1],[1,2],[2,4]].map(range=>({range,certificates:0,checks:0,newDuals:0,strict:0,maxDen:0n}))
function works({A,b,c,t},{y,D}){
 if(D<=0n||y.length!==A.length||y.some(z=>z<0n))return false
 for(let j=0;j<c.length;j++){
  const z=y.reduce((s,v,i)=>v?s+v*BigInt(A[i][j]):s,0n)
  if(z<D*BigInt(c[j]))return false
 }
 return y.reduce((s,v,i)=>s+v*BigInt(b[i]),0n)<=D*BigInt(t)
}
function verify(x){
 const bank=[]
 for(const item of out){
  const obj=system(x,...item.range),{A,b,c,t}=obj
  let ans=bank.find(sol=>works(obj,sol))
  if(!ans){
   ans=dual(A,b,c)
   bank.push(ans)
   item.newDuals++
  }
  assert(works(obj,ans))
  const {y,D}=ans
  if(y.reduce((s,v,i)=>s+v*BigInt(b[i]),0n)<D*BigInt(t))item.strict++
  if(item.maxDen<D)item.maxDen=D
  item.checks+=c.length+1;item.certificates++
  if(process.argv.includes('--export'))console.log(JSON.stringify([item.range,c,t,y.map(String),String(D)]))
 }
}
const O=[0,0,0,1],A=[[0,0,1],[0,1,1],[1,1,1]]
let cones=0
const solved=new Set()
for(let rank=0;rank<3;rank++){
 const B=r=>A.map(row=>{
  const w=row.slice()
  const c=w.splice(rank,1)[0];return [...w,c,r]
 })
 const conesHere=[[O,...B(8)]]
 for(const [l,r] of [[8,5],[5,4],[4,3],[3,2],[2,1]]){
  for(let i=0;i<3;i++)conesHere.push([...B(l).slice(0,i+1),...B(r).slice(i)])
 }
 for(const V of conesHere){
  const terms=Object.values(expand(V))
  assert(terms.length===84)
  for(const x of terms){
   const key=x.join()
   if(!solved.has(key)){
    verify(x);solved.add(key)
   }
  }
  cones++
 }
}
assert(cones===48&&solved.size===2296)
console.log(JSON.stringify({cones,total:cones*84,out},(k,v)=>typeof v==='bigint'?String(v):v))
