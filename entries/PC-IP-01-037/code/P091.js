"use strict"
const assert=require("node:assert/strict")
let laws=0,tests=0,raised=0,zero=0,positive=0,negative=0
const X=(x,m)=>BigInt(x)**BigInt(m)
for(let a of [6,9,12,15,18,24,30])for(let c=0;3*c<=a;c++){
 const N=3*a*a+c*c,B=(a-c)**2,Y=N-B,V=2*a*(a-c),W=a*a-c*c
 for(let i=a;i>=0;i--)for(let j=i;j>=0;j--)for(let k=j;k>=0;k--)for(let l=k;l>=0;l--){
  const e=N-i*i-j*j-k*k-l*l
  if(2*e>=B||e<=0||i+j+k+l>3*a+c)continue
  if((a-i)**2+(a-j)**2+(a-k)**2+(c-l)**2>e)continue
  laws++
  if(c===0)zero++
  if(l<c)raised++
  if(l>c)positive++
  let s=[i,j,k],A=[],D=[],H=[]
  for(let x=0;x<3;x++){
   let p=s[x],u=s[(x+1)%3],v=s[(x+2)%3]
   let r=p*Math.max(c,l)
   A.push(2*(u*v+r));D.push(2*Math.abs(u*v-r))
   let h=u*u+v*v-p*p-l*l
   if(h<0)negative++
   H.push(Math.abs(h))
  }
  for(let [v,z] of [[A,Y],[D,V]]){
   v.sort((p,q)=>q-p)
   let t=0
   for(let a of v){t+=a-z;assert(t<=e)}
  }
  assert(Math.max(...H)<=W+e)
  for(let m of [8,10,12,18,22]){
   function M(t){return X(t+e,m)+X(t-e,m)}
   const direct=[...A,...D,...H].reduce((z,h)=>z+M(h),0n)
   assert(direct<=M(Y+e)+2n*M(Y)+M(V+e)+2n*M(V)+3n*M(W+e))
   tests++
  }
 }
}
console.log(JSON.stringify({laws,tests,raised,zero,positive,negative}))
