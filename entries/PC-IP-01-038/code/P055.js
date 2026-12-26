'use strict'
const assert=require('node:assert/strict')
function pairings(I){return !I.length?[[]]:I.slice(1).flatMap((j,k)=>pairings(I.filter((_,i)=>i!==0&&i!==k+1)).map(t=>[I[0],j,...t]))}
const splits=pairings([0,1,2,3,4,5]);assert.equal(splits.length,15)
// Exact XOR quadruple counts. The rank limit is checked on entry to each box.
function quad(a,b,c,d,H){
 if(!a||!b||!c||!d)return 0
 if(a===H||b===H||c===H||d===H)return a*b*c*d/H
 const p=H/2
 if(Math.max(a,b,c,d)<=p)return quad(a,b,c,d,p)
 let total=0
 for(const i of [0,3,5,6,9,10,12,15]){
  let A=i&1?a-p:Math.min(a,p),B=i&2?b-p:Math.min(b,p),C=i&4?c-p:Math.min(c,p),D=i&8?d-p:Math.min(d,p)
  if(A>0&&B>0&&C>0&&D>0)total+=quad(A,B,C,D,p)
 }
 return total
}
let leaves=0,peak=0,depth=0,old=0,extra=0
function box(l,u,H,active,k){
 assert(k<=72&&H<=1024);peak=Math.max(peak,H);depth=Math.max(depth,k)
 const cache=[]
 function E(i,j,k,n){
  // Only 5 can repeat. Digits 0..4 are binary and the last is a multiplicity.
  const ix=(1<<i)+(1<<j)+(1<<k)+(1<<n)
  if(cache[ix]===undefined)cache[ix]=quad(l[i],l[j],l[k],l[n],H)
  return cache[ix]
 }
 const z=u.map(x=>x+H),hh=H**3,Z=z.map(BigInt),U=u.map(BigInt),Q=BigInt(hh)
 const L=(i,j,k)=>Z[i]*Z[j]*Z[k]*(Q+U[i]*U[j]*U[k])
 const next=[]
 for(const id of active){
  const s=splits[id],p=z[s[0]]*z[s[2]]*z[s[4]]*Math.min(z[s[1]],z[s[3]],z[s[5]])
  let m=hh
  for(let t=0;t<6;t+=2)m+=E(s[t],s[t+1],5,5)+E(s[t],s[t+1],s[(t+2)%6],s[(t+3)%6])
  for(let i=0;i<2;i++)for(let j=2;j<4;j++)for(let v=4;v<6;v++)m+=E(s[i],s[j],s[v],5)
  if(5*p<=9*m*H){old++;continue}
  let found=false
  const bound=81n*(Q*BigInt(m))**2n
  for(let e=0;e<2&&!found;e++)for(let f=0;f<2&&!found;f++){
   const left=L(s[0],s[2+e],s[4+f]),right=L(s[1],s[3-e],s[5-f])
   if(25n*left*right<=bound)found=true
  }
  if(found)extra++;else next.push(id)
 }
 if(!next.length){leaves++;return}
 let j=0
 for(let i=1;i<6;i++)if((u[i]-l[i])*(l[j]+H)>=(u[j]-l[j])*(l[i]+H))j=i
 assert(u[j]>l[j]);if((u[j]-l[j])%2){l=l.map(x=>2*x);u=u.map(x=>2*x);H*=2}
 const t=(l[j]+u[j])/2
 box(l,u.map((x,i)=>i<=j?Math.min(x,t):x),H,next,k+1)
 box(l.map((x,i)=>i>=j?Math.max(x,t):x),u,H,next,k+1)
}
box(Array(6).fill(0),Array(6).fill(1),1,splits.map((_,i)=>i),0)
console.log(JSON.stringify({leaves,peak,depth,old,extra}))
