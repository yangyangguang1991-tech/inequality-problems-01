'use strict'
const assert=require('node:assert/strict')
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i))
const sum=v=>v.reduce((a,b)=>a+b,0n)
const sq=x=>x*x
const add=([a,b],[c,d])=>[a+c,b+d]
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c]
const adj=([a,b])=>[a,-b]
const scale=([a,b],s)=>[a*s,b*s]
const mat=(n,f)=>seq(n,i=>seq(n,j=>f(i,j)))
function parity(i){let p=0;for(;i;i&=i-1)p^=1;return p}
const counts={cbProjectors:0,complexProjectors:0,instances:0,rows:0,cbRows:0,
  offDiagonalPairs:0,amgmNonzeroPairs:0,chords:0,strictChords:0,cbMoments:0,complexMoments:0}

// P/r is the last q coordinate projector conjugated by a complex reflection.
function projector(n,q,seed){
 const z=seq(n,i=>[BigInt(1+(i+seed)%5),BigInt((i*i+seed*i+2)%7-3)])
 const w=seed?sum(z.map(([x,y])=>x*x+y*y)):1n,r=w*w
 const U=mat(n,(i,j)=>add([i===j?w:0n,0n],scale(mul(z[i],adj(z[j])),seed?-2n:0n)))
 const P=mat(n,(i,j)=>U[i].slice(n-q).reduce((s,u,k)=>add(s,mul(u,adj(U[j][n-q+k]))),[0n,0n]))
 assert.equal(sum(P.map((v,i)=>v[i][0])),BigInt(q)*r)
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
  assert.deepEqual(P[i][j],adj(P[j][i]))
  assert.deepEqual(P[i].reduce((s,u,k)=>add(s,mul(u,P[k][j])),[0n,0n]),scale(P[i][j],r))
 }
 if(seed){assert(P.flat().some(z=>z[1]!==0n));counts.complexProjectors++}
 else counts.cbProjectors++
 return {P,r}
}

// Direct Gaussian-integer tr(M W_x M W_y). Pauli phases are fixed up to sign.
function correlations(M,cb){
 const n=M.length
 const W=seq(n*n,x=>{
  const u=x%n,v=Math.floor(x/n)
  return {u,p:parity(u&v),s:seq(n,i=>parity(i&v)?-1n:1n)}
 })
 return mat(n*n,(i,j)=>{
  const x=W[i],y=W[j]
  if(cb&&x.u!==y.u)return 0n // diagonal M cannot change a shift
  let a=0n,b=0n
  for(let k=0;k<n;k++)for(let l=0;l<n;l++){
   if(cb&&l!==(k^y.u))continue
   const [c,d]=mul(M[l][k^y.u],M[k][l^x.u]),s=y.s[k]*x.s[l]
   a+=s*c;b+=s*d
  }
  for(let t=0;t<x.p+y.p;t++) [a,b]=[-b,a]
  assert.equal(b,0n)
  return a
 })
}

function check(n,q,seed,{P,r},a,d){
 // b=a/d. Correlations, h and D in the row formula are scaled by s².
 const D=BigInt(n),Q=BigInt(q),L=D/Q,s=d*r,Z=D*s*s,c=2n*d-a
 const h0=Q*a*c*r*r,h1=2n*Q*a*d*r*r,N=Z-h0
 const A=Z*(2n*d*d-c*c)/(d*d),B=2n*Z*Q*s*s*a*c*(c-d)/(d**3n)
 const M=mat(n,(i,j)=>add([i===j?s:0n,0n],scale(P[i][j],-a)))
 const T=correlations(M,!seed),h=T.map((row,i)=>Z-row[i])
 assert.equal(sum(h),D*(Q*h0+(D-Q)*h1))
 counts.instances++
 for(const [i,row] of T.entries()){
  const x=h[i]
  assert(h0<=x&&x<=h1&&2n*h1<=Z)
  if(c*c>2n*d*d)assert(27n*c*c*x<=16n*Z*d*d)
  let off=0n,nz=0
  for(const [j,v] of row.entries())if(i!==j){
   assert.equal(v,T[j][i])
   assert(v*v<=x*h[j])
   off+=v*v
   if(v){nz++;if(!seed)assert(v*v===x*x&&h[j]===x)}
   counts.offDiagonalPairs++
  }
  assert.equal(off,A*x+B-x*x)
  counts.rows++
  if(!seed){
   const same=i%n<q
   assert.equal(x,same?h0:h1)
   assert.equal(BigInt(nz),a?(same?L:L/2n)-1n:0n)
   counts.cbRows++
  }
 }
 for(const m of [4n,6n,8n,12n]){
  const f=x=>(Z-x)**m-x**m+A*x**(m-1n)+B*x**(m-2n)
  const f0=f(h0),f1=f(h1),w=h.map(x=>x**(m-2n))
  let direct=0n,majorant=0n
  for(const [i,row] of T.entries()){
   const x=h[i],fx=f(x)
   if(h0<h1){
    const gap=(h1-x)*f0+(x-h0)*f1-(h1-h0)*fx
    assert(gap>=0n)
    if(h0<x&&x<h1){assert(gap>0n);counts.strictChords++}
    counts.chords++
   }else assert.equal(fx,f0)
   majorant+=fx
   for(const [j,v] of row.entries())if(v){
    direct+=v**m
    if(i!==j){
     assert(2n*v**m<=sq(v)*(w[i]+w[j]))
     counts.amgmNonzeroPairs++
    }
   }
  }
  // D² N^m times the proposed normalized moment.
  const exact=D*Q*(N**m+(L-1n)*h0**m)+D*(D-Q)*((Z-h1)**m+(L/2n-1n)*h1**m)
  assert.equal(exact,D*(Q*f0+(D-Q)*f1))
  assert(direct<=majorant&&majorant<=exact)
  if(seed){if(a)assert(direct<exact);counts.complexMoments++}
  else {assert.equal(direct,exact);counts.cbMoments++}
 }
}
for(const n of [4,8,16])for(let q=1;4*q<=n;q*=2)
 for(const seed of (n<=8?[0,1,2,3]:[0])){
  const proj=projector(n,q,seed)
  for(const [a,d] of [[0n,1n],[1n,5n],[1n,2n],[2n,3n],[1n,1n]])check(n,q,seed,proj,a,d)
 }
console.log(JSON.stringify(counts))
