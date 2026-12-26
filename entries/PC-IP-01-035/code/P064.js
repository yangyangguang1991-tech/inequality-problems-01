'use strict'
const assert=require('node:assert/strict')
const X=[1,1,2,2,0],Y=[1,-1,4,-4,6],Z=[1,1,-2,-2,0],T=[1,-1,0,0,-2],U=[1,-1,-4,4,6]
const add=(x,y)=>x.map((v,i)=>v+y[i])
const mul=(x,y)=>{
 const z=Array(x.length+y.length-1).fill(0)
 x.forEach((v,i)=>y.forEach((w,j)=>z[i+j]+=v*w))
 return z
}
function gram(x,y){
 const L=[[4,1],[4,-1],[2,1],[2,-1],[0,1]]
 let a=Array(9).fill(0)
 for(let i=0;i<5;i++)for(let j=0;j<5;j++){
  const M=L[Math.min(i,j)],m=L[Math.max(i,j)]
  let b=M.map((v,l)=>4*v-3*m[l])
  for(let d=0;d<7;d++)b=mul(b,m)
  a=add(a,b.map(v=>v*x[i]*y[j]))
 }
 let sum=0
 for(const v of a){sum+=v;assert(Number.isSafeInteger(sum)&&sum>=0)}
 return a
}
const table=[X,Y,Z,T,Y.map((v,i)=>2*v-U[i])].map(x=>gram(x,U))
assert.deepEqual(table,[
 [0,184320,0,50176,0,8960,0,1152,-108],
 [0,0,344064,-114688,0,28672,-16128,2688,-108],
 [0,208896,0,64512,0,5376,0,384,36],
 [0,0,430080,-229376,107520,-28672,0,-384,36],
 [0,0,172032,114688,-215040,143360,-48384,8832,-108]])
let identities=0,walsh=0
for(let a=0n;a<=8n;a++)for(let b=0n;b<=a;b++)
for(let c=0n;c<=b;c++)for(let d=0n;d<=c;d++){
 const t=[a,b,c,d].map(x=>x*x)
 const [one,s,u,v]=t.reduce((ar,x)=>ar.map((h,i)=>h+(i?ar[i-1]*x:0n)),[1n,0n,0n,0n])
 const det=a*b*c*d,C=4n*u+24n*det,H=64n*(v+s*det),K=256n*u*det+512n*det*det+64n*s*v
 const roots=[a+b+c+d,a+b-c-d,a-b+c-d,a-b-c+d].map(y=>y*y)
 for(const z of [-11n,0n,1n,5n,180n]){
  const w=z-s,f=roots.reduce((g,y)=>g*(z-y),1n)
  assert.equal(f,(w*w-C)**2n-H*w-K)
  assert.equal(f,(w*w-4n*(u-2n*det))**2n-64n*z*(v+det*w))
  identities++
 }
 if(!d){
  // Logarithmic derivative in (V3), verified as a polynomial.
  for(const z of [-4n,0n,1n,5n,9n,73n]){
   const w=z-s,Q=w*w-4n*u,P=roots.reduce((a,y)=>a*(z-y),1n)
   const P1=roots.reduce((a,_,i)=>a+roots.reduce((b,y,j)=>b*(i===j?1n:z-y),1n),0n)
   assert.equal(P1*Q-4n*w*P,4n*v*(48n*Q+64n*s*w+256n*u))
   identities++
  }
 }
}
for(let t=0;t<=32;t++)for(const z of [0,t,64-t,64+t,128-t,128+t]){
 const h=x=>Math.sign(x)*Math.max(0,Math.abs(x)-z)
 const u=[128+t,128-t,64+t,64-t,t].map(h)
 const [a,b,c,d,e]=[X,Y,Z,T,U].map(row=>row.reduce((s,y,i)=>s+y*u[i],0))
 assert(a>=b&&b>=d&&d>=0&&a>=c&&c>=d&&d>=e)
 for(let j=0;j<32;j++){
  const s=Array.from({length:5},(_,l)=>(j>>l)&1?-1:1)
  const sum=s.slice(0,4).reduce((x,y)=>x+y,0),prod=s.slice(0,4).reduce((x,y)=>x*y,1)
  const val=a*sum+b*s[4]+c*sum*prod+d*(sum*sum-4)*s[4]/2+e*prod*s[4]
  assert(val===16*h(32*sum+t*s[4]));walsh++
 }
}
// Rational margins used in (V9), the contour bound, and (V15).
const n=20000n
for(let j=1n;j<=4n;j++){
 let D=7n*(n-6n),s=0n,q=1n
 for(let l=1n;l<=j;l++){
  q=q*(j-l+1n)*(4n+l)*50n/l
  s+=q*D**(j-l)
 }
 assert(2n*s<D**j)
}
assert(49n*10n**20n>100n*4n*64n*24n*2n**6n*5n**6n*4n)
assert(10n**44n*n*n*988n**n<1000n**n)
assert(1016n**2n>=1031000n&&177n**2n>=31000n&&3n*613n**2n>=1124000n)
assert((1016n+177n)**2n<=4n*387n*970n)
assert(1265n**2n*1000n<=4682n*361n*947n)
assert(4n*5682n<=15n*2n*947n)
console.log(JSON.stringify({identities,walsh,polynomials:table.length,threshold:Number(n)}))
