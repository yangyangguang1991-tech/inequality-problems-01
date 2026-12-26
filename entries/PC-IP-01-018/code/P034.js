"use strict"
const assert=require("node:assert/strict")
const Z=BigInt
function gcd(a,b){a=a<0n?-a:a;while(b){const r=a%b;a=b;b=r}return a}
function rat(a,b=1n){
  a=Z(a);b=Z(b);assert(b>0n)
  const d=gcd(a,b);return [a/d,b/d]
}
const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1])
const neg=a=>[-a[0],a[1]]
const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1])
const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0
const cell=(a,b=1n)=>[rat(a,b),rat(a,b)]
const sum=(x,y)=>[add(x[0],y[0]),add(x[1],y[1])]
const diff=(x,y)=>[add(x[0],neg(y[1])),add(x[1],neg(y[0]))]
function prod(x,y){
  const vals=[mul(x[0],y[0]),mul(x[0],y[1]),mul(x[1],y[0]),mul(x[1],y[1])].sort(cmp)
  return [vals[0],vals[3]]
}
function div(x,y){
  assert(y[0][0]>0n)
  return prod(x,[rat(y[1][1],y[1][0]),rat(y[0][1],y[0][0])])
}
const power=(x,i)=>i===0?cell(1):prod(x,power(x,i-1))
function pAdd(a,b){return Array.from({length:Math.max(a.length,b.length)},(_,j)=>(a[j]||0n)+(b[j]||0n))}
const pScale=(a,t)=>a.map(v=>v*t)
function pProd(a,b){return a.reduce((s,t,i)=>pAdd(s,[...Array(i).fill(0n),...pScale(b,t)]),[])}
function polynomial(b,e){
  const h=b+e,S=[1n,b],K=[0n,2n,0n,-b],N=[0n,2n*(h+1n),3n*b,-b*e]
  const square=pProd(S,S)
  const full=[pScale(square,4n),pScale(pProd(N,N),-1n),pScale(pProd(pAdd(pScale(S,2n),N),K),-2n),
    [0n,0n,...pScale(square,12n)],pScale(pProd(K,K),3n*h),[0n,0n,0n,0n,...pScale(square,-3n*b)]].reduce(pAdd,[])
  const expanded=e===1n?
    [4n,8n*(b-1n),-20n*b-8n,-12n*b*b-8n*b,3n*b*b+5n*b,6n*b*b,0n]:
    [4n,8n*(b-1n),-28n*b-24n,-12n*b*b-20n*b,7n*b*b+17n*b,12n*b*b,-2n*b*b]
  assert.equal(full.join(),expanded.join());return full
}
function isqrt(v){
  if(v<2n)return v
  let x=v,y=(x+1n)/2n
  while(y<x){x=y;y=(x+v/x)/2n}
  return x
}
const den=2n**108n
function P(a,n){return a.reduceRight((s,t,i)=>s*n+t*den**Z(a.length-1-i),0n)}
function height(b,e){
  const h=b+e,a=polynomial(b,e)
  let lo=0n,hi=isqrt(2n*den*den/b)
  assert(P(a,lo)>0n && P(a,hi)<0n)
  while(hi-lo>1n){
    const mid=(lo+hi)/2n
    if(P(a,mid)>0n)lo=mid;else hi=mid
  }
  const z=[rat(lo,den),rat(hi,den)],half=prod(cell(b,2),power(z,2))
  const k=div(prod(z,diff(cell(1),half)),sum(cell(1),prod(cell(b),z)))
  const L=sum(sum(z,half),prod(cell(h),k))
  const top=sum(diff(diff(sum(L,power(L,2)),power(z,2)),prod(cell(h),power(k,2))),prod(cell(b,4),power(z,4)))
  return div(top,power(sum(cell(1),L),3))
}
function scaledFloor(x,factor){
  return x.map(t=>t[0]*factor/t[1])
}
function within(x,lo,hi,scale){
  assert(cmp(x[0],rat(lo,scale))>0 && cmp(x[1],rat(hi,scale))<0)
}
let coefficients=0,heights=0,asymptoticChecks=0
for(let b=1n;b<=50n;b++)for(const e of [1n,2n]){polynomial(b,e);coefficients++}
for(let b=1n;b<=35n;b++){
  const A=height(b,1n),B=height(b,2n),H=height(b+1n,1n)
  assert(cmp(A[1],B[0])<0 && cmp(B[1],H[0])<0)
  heights+=3
}
const example=scaledFloor(height(1n,1n),10n**12n)
assert.equal(example[0],214593295296n);assert.equal(example[0],example[1])
for(const root of [1000n,10000n]){
  const m=root*root,b=m-2n,A=height(b,1n),B=height(b,2n),H=height(b+1n,1n)
  const ordinary=prod(diff(B,A),cell(m*m))
  const branch=prod(diff(H,B),cell((m+1n)**2n))
  within(ordinary,54n,57n,1000n);within(branch,68n,71n,1000n)
  const correction=prod(sum(diff(A,cell(1,4)),cell(1,8n*m)),cell(root**3n))
  within(correction,135n,137n,1000n);asymptoticChecks+=3
}
console.log(JSON.stringify({coefficients,heights,exampleFloor:example[0].toString(),asymptoticChecks}))
