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
function system(x){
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
 for(let z=0;z<500;z++){
  let j=-1
  for(let u=0;u<n+m;u++)if(row[u]<0n&&(j<0||row[u]<row[j]))j=u
  if(j<0)return {y:row.slice(n,n+m),D}
  let p=-1
  for(let k=0;k<m;k++){
   if(rows[k][j]<=0n)continue
   if(p<0||rows[k].at(-1)*rows[p][j]<rows[p].at(-1)*rows[k][j])p=k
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
let maxDen=0n,checks=0,certificates=0
function verify({A,b,c,t}){
 assert(A.length===80&&c.length===44)
 const {y,D}=dual(A,b,c)
 assert(D>0n)
 assert(y.length===A.length&&y.every(z=>z>=0n))
 for(let j=0;j<c.length;j++){
  const z=y.reduce((s,v,i)=>s+v*BigInt(A[i][j]),0n)
  assert(z>=D*BigInt(c[j]))
 }
 assert(y.reduce((s,v,i)=>s+v*BigInt(b[i]),0n)===D*BigInt(t))
 if(D>maxDen)maxDen=D
 checks+=c.length+1;certificates++
}
const O=[0,0,0,1],A=[[0,0,1,1],[0,1,1,1],[1,1,1,1]]
const B=A.map(([x,y,z])=>[x,y,z,2])
for(const V of [[O,...B],...A.map((_,i)=>[...B.slice(0,i+1),...A.slice(i)])]){
 const terms=Object.values(expand(V))
 assert(terms.length===84)
 for(const x of terms)verify(system(x))
}
console.log(JSON.stringify({certificates,checks,maxDen:String(maxDen)}))
