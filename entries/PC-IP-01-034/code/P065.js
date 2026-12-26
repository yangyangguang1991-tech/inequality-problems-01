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
const range=[0,1,2,3,4]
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
   for(let k=0;k<D;k+=4)for(let i=0;i<4;i++){
    W[order[k+i]]=range.map(j=>vec(4,l=>scale(T[order[k+l]][j],sgn(i&l))).reduce(add))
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
const matrix=(n,f)=>vec(n,i=>vec(n,j=>f(i,j)))
function psd(A){
 // Fraction-free elimination, deleting a zero diagonal only on a zero row.
 let h=1n
 while(A.length){
  const p=real(A[0][0])
  assert(p>=0n)
  if(p===0n){
   assert(A[0].every(v=>norm(v)===0n));A=A.slice(1).map(row=>row.slice(1))
   continue
  }
  A=matrix(A.length-1,(i,j)=>{
   const v=add(scale(A[i+1][j+1],p),scale(mul(A[i+1][0],A[0][j+1]),-1n))
   assert(v.every(t=>t%h===0n))
   return v.map(t=>t/h)
  })
  h=p
 }
}
const odd=vec(32,m=>range.filter(i=>m>>i&1)).filter(I=>I.length%2)
let matrices=0,grams=0,hinges=0,moments=0
for(const D of [8,16])for(const seed of [0,73,891,2051]){
 const arr=compress(D,seed),N=BigInt(D),S=256n**5n
 const coeff=arr.map(A=>odd.map(I=>real(det(A,I,I))*256n**BigInt(5-I.length)))
 const r=coeff.map(sum)
 assert.equal(r[0],16n*S)
 const gram=matrix(16,(i,j)=>sum(coeff.map(v=>v[i]*v[j])))
 for(let i=0;i<16;i++){
  assert(gram[i].every(x=>x>=0n));assert(sum(gram[i])<=2n*N*S*S)
  grams++
 }
 const R=matrix(D,(i,j)=>{
  const v=i^j
  return vec(D,z=>rot([sgn(z&j)*r[z*D+v],0n],bit(z&v))).reduce(add)
 })
 for(let i=0;i<D;i++)for(let j=0;j<D;j++)assert.deepEqual(R[i][j],conj(R[j][i]))
 psd(R)
 psd(matrix(D,(i,j)=>add([i===j?2n*N*S:0n,0n],scale(R[i][j],-1n))))
 const purity=sum(r.map(t=>t*t))
 assert(purity<=32n*N*S*S)
 if(D===8||seed===0)assert.equal(purity,32n*N*S*S)
 matrices++
 const weights=[[7n,5n,4n,2n,1n],[9n,-7n,4n,3n,-2n],[4n,4n,4n,4n,4n],[4n,-4n,-4n,4n,1n],[5n,5n,5n,-5n,3n],[7n,7n,7n,7n,0n]]
 for(const t of weights){
  const abs=x=>x<0n?-x:x
  const vals=arr.map(A=>abs(sum(range.map(i=>real(A[i][i])*t[i]))))
  const L=sum(t.map(abs)),b=abs(t[4])
  for(let j=0n;j<=2n*b;j++){
   const s=(L-j)*256n
   assert(8n*sum(vals.map(x=>x>s?(x-s)**2n:0n))<=N*(j*256n)**2n)
   hinges++
  }
  if(abs(t[0])===abs(t[3]))for(let p=8n;p<=15n;p++){
   const z=8n*sum(vals.map(x=>x**p)),a=t[0]
   const cap=N*256n**p*((4n*a+b)**p+(4n*a-b)**p+6n*b**p)
   assert(z<=cap)
   if(!seed&&t[0]*t[1]*t[2]*t[3]>0n)assert.equal(z,cap)
   moments++
  }
 }
}
console.log(JSON.stringify({matrices,grams,hinges,moments}))
