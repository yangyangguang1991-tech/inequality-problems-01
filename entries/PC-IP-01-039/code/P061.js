'use strict'
const assert=require('node:assert/strict')
const vec=(n,f)=>Array.from({length:n},(_,i)=>f(i))
const sum=a=>a.reduce((b,c)=>b+c,0n)
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c]
const add=([a,b],[c,d])=>[a+c,b+d]
const conj=([a,b])=>[a,-b]
const scale=([a,b],c)=>[a*c,b*c]
const norm=([a,b])=>a*a+b*b
const rot=([a,b],i)=>[[a,b],[-b,a],[-a,-b],[b,-a]][i&3]
function bit(x){let v=0;for(;x;x&=x-1)v^=1;return v}
const sgn=x=>bit(x)?-1n:1n
const range=[0,1,2,3]
const mat=f=>range.map(i=>range.map(j=>f(i,j)))
function det(A,I=range,J=range){
 if(I.length===1)return A[I[0]][J[0]]
 return J.map((j,k)=>scale(mul(A[I[0]][j],det(A,I.slice(1),J.filter(x=>x!==j))),k%2?-1n:1n)).reduce(add)
}
function real([a,b]){assert.equal(b,0n);return a}
// Every frame has common denominator 2^4. Four rounds of phased
// Walsh rotations on nonconsecutive rows, or a scaled CB embedding.
function compress(D,seed){
 let V=vec(D,i=>range.map(j=>[BigInt(+(i===j)),0n]))
 let state=seed
 function rnd(){state=(Math.imul(1664525,state)+1013904223)>>>0;return state>>>8}
 for(let step=0;step<4;step++){
  const order=vec(D,i=>i)
  for(let i=D-1;i>0;i--){let j=rnd()%(i+1);[order[j],order[i]]=[order[i],order[j]]}
  let W=V.map(row=>row.map(v=>scale(v,2n)))
  if(seed){
   const T=V.map(row=>{const k=rnd()%4;return row.map(v=>rot(v,k))})
   for(let k=0;k<D;k+=4)for(let i of range){
    W[order[k+i]]=range.map(j=>range.map(l=>scale(T[order[k+l]][j],sgn(i&l))).reduce(add))
   }
  }
  V=W
 }
 let arr=vec(D*D,p=>{
  const v=p%D,z=Math.floor(p/D)
  return mat((i,j)=>rot(V.map((row,k)=>scale(mul(conj(V[k^v][i]),row[j]),sgn(k&z))).reduce(add),bit(v&z)))
 })
 assert.deepEqual(arr[0],mat((i,j)=>[i===j?256n:0n,0n]))
 if(seed)assert(arr.some(A=>A.flat().some(z=>z[1]!==0n)))
 return arr
}
const sets=[[],range.map(i=>[i]),[[0,1],[0,2],[1,2],[0,3],[1,3],[2,3]],
 [3,2,1,0].map(i=>range.filter(j=>i!==j)),[range]]
const weights=[[9n,6n,4n,1n],[5n,5n,3n,0n],[1n,1n,1n,1n]]
const descending=v=>v.slice().sort((a,b)=>a>b?-1:a<b?1:0)
const report={frames:0,paulis:0,gramMinors:0,prefixes:0,moments:0,rawPairs:0}
function features(A){
 const out=[]
 for(let d=1;d<=4;d++){
  const I=sets[d],H=I.map(r=>I.map(c=>norm(det(A,r,c))))
  for(let i=1;i<=(d===2?3:d===4?1:4);i++)for(let j=1;j<=i;j++)
   out.push(sum(H.slice(0,i).map(row=>sum(row.slice(0,j)))))
  for(const w of weights){
   const t=I.map(r=>r.reduce((v,j)=>v*w[j]**2n,1n))
   out.push(sum(H.map((row,i)=>t[i]*sum(row.map((v,j)=>t[j]*v)))))
  }
 }
 out.push(real(det(A))<0n?-real(det(A)):real(det(A)))
 return out
}
function gram(D,arr){
 const B=BigInt(D),r=256n
 const a=arr.map(A=>range.map(i=>real(A[i][i])))
 const c=arr.map(A=>range.map(i=>real(det(A,sets[3][3-i],sets[3][3-i]))))
 const dot=(X,Y,i,j)=>sum(X.map((v,k)=>v[i]*Y[k][j]))
 const rho=dot(a,c,0,0)
 assert(rho>=0n&&rho<=B*r**4n)
 const G=mat((i,j)=>{
  assert.equal(dot(a,a,i,j),i===j?B*r*r:0n)
  assert.equal(dot(a,c,i,j),i===j?rho:0n)
  const e=dot(c,c,i,j)
  assert(e>=0n)
  return [(i===j?B*r**6n:0n)-e,0n]
 })
 for(let d=1;d<=4;d++)for(const I of sets[d]){
  assert(real(det(G,I,I))>=0n);report.gramMinors++
 }
 report.frames++;report.paulis+=arr.length
}
const M={}
for(const D of [4,8,16]){
 const cb=M[D]=[compress(D,0),compress(D,73+D),compress(D,891+D)]
 const ref=cb[0].map(features)
 for(const [k,arr] of cb.entries()){
  gram(D,arr)
  const f=arr.map(features)
  for(let j=0;j<ref[0].length;j++){
   const a=descending(f.map(r=>r[j])),b=descending(ref.map(r=>r[j]))
   let g=0n
   for(let i=0;i<a.length;i++){
    g+=b[i]-a[i];assert(g>=0n)
    report.prefixes++
   }
  }
 }
}
for(const [D,E] of [[4,4],[4,8],[8,16]])for(const w of weights)for(const k of [0,1,2]){
 const sums=[0n,0n,0n]
 for(const A of M[D][k])for(const B of M[E][k===0?0:3-k]){
  const x=real(mat((i,j)=>scale(mul(A[i][j],B[i][j]),w[i]*w[j])).flat().reduce(add))
  for(let j=0;j<3;j++)sums[j]+=x**BigInt(4+2*j)
  report.rawPairs++
 }
 for(let j=0;j<3;j++){
  const m=BigInt(4+2*j)
  const cb=sum(range.flatMap(v=>range.map(z=>sum(range.map(i=>sgn(i&z)*w[i]*w[i^v]))**m)))
  const rhs=BigInt(D*E)*65536n**m*cb
  if(!k)assert.equal(4n*sums[j],rhs)
  else assert(4n*sums[j]<=rhs)
  report.moments++
 }
}
// Exact decimal comparisons in (M4)-(M6).
assert(2n*53n*947n>100000n&&53n*1000n<56n*947n)
assert(1028n**2n>=1056000n&&237n**2n>=56000n&&3n*639n**2n>=1224000n)
assert(1265n**2n*1000n<=361n*947n*(6n*947n-1000n))
console.log(JSON.stringify(report))
