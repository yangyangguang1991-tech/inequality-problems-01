"use strict"
const assert=require("node:assert/strict")
// Exact polynomial identity in w, t, v. A monomial is encoded by three digits.
const plus=(...F)=>{
 const R={}
 for(const f of F)for(const [i,c] of Object.entries(f)){
  R[i]=(R[i]||0)+c
  if(R[i]===0)delete R[i]
 }
 return R
}
const mul=(...F)=>F.reduce((a,b)=>{
 const R={}
 for(const [i,x] of Object.entries(a))for(const [j,y] of Object.entries(b)){
  const k=+i+(+j)
  R[k]=(R[k]||0)+x*y
 }
 return plus(R)
},{0:1})
const c=x=>({0:x}),w={100:1},t={10:1},v={1:1},sqr=x=>mul(x,x)
const gap=plus(mul(c(3),w,w,w,w),mul(c(4),v,w,w,w),mul(c(3),t,t,t,t),mul(c(8),v,t,t,t),
               mul(c(6),v,v,t,t),mul(c(-6),sqr(plus(w,v)),t,t))
const product=mul(sqr(plus(w,mul(c(-1),t))),plus(mul(c(3),sqr(plus(w,t))),mul(c(4),v,plus(w,mul(c(2),t)))))
assert.deepEqual(gap,product)
let pairs=0,tests=0,zero=0,cutoff=0
for(let d=1;d<=12;d++)for(let e=0;e<d;e++)for(let h=1;h<=12;h++)for(let j=0;j<h;j++){
 const a=h-j,b=d-e,V=e*h-j*d
 if(V<0)continue
 pairs++
 for(let x=0;x<=d;x++)for(let y=0;y<=h;y++){
  const W=a*x-V,T=b*y,U=Math.max(0,W)
  const value=3*U**4+4*V*U**3+3*T**4+8*V*T**3+6*V**2*T**2-6*(a*x)**2*T**2
  assert(Number.isSafeInteger(value)&&value>=0)
  assert.equal(value===0,T===U)
  if((x===d&&y===h)||(x===e&&y===j))assert.equal(value,0)
  if(!value)zero++
  if(W<0)cutoff++
  tests++
 }
}
console.log(JSON.stringify({gap,pairs,tests,zero,cutoff}))
