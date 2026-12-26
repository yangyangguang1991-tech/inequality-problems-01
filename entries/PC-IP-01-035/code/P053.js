"use strict"
const assert=require("node:assert/strict")
const seq=n=>Array.from({length:n},(_,i)=>i)
function choose(a,k){return !k?[[]]:a.flatMap((x,i)=>choose(a.slice(i+1),k-1).map(t=>[x,...t]))}
const plus=([a,b],[c,d])=>[a+c,b+d],minus=([a,b],[c,d])=>[a-c,b-d]
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],conj=([a,b])=>[a,-b]
const scale=([a,b],z)=>[a*z,b*z],norm=([a,b])=>a*a+b*b,zero=[0n,0n]
const sum=a=>a.reduce((s,x)=>s+x,0n),prod=a=>a.reduce((s,x)=>s*x,1n),sumc=a=>a.reduce(plus,zero)
function det(B){
 if(B.length===1)return B[0][0]
 let z=zero
 for(let j=0;j<B.length;j++)if(norm(B[0][j])){
  const q=mul(B[0][j],det(B.slice(1).map(row=>row.filter((_,k)=>k!==j))))
  z=j%2?minus(z,q):plus(z,q)
 }
 return z
}
const labels=seq(8),sets=choose(labels,4),isPlane=I=>I.reduce((x,y)=>x^y,0)===0
function make(d,steps){
  const rows=seq(d).map(i=>labels.map(j=>[BigInt(i===j),0n]))
  let s=1n
  for(let k=0;k<steps;k++){
   const bit=[1,8,2,4,8,1][k]
   for(let i=0;i<d;i++)if(!(i&bit)){
    const j=i^bit,phase=[[1n,0n],[0n,1n],[-1n,0n],[0n,-1n]][(i*i+3*k+i*k+(i>>2))%4]
    const a=rows[i],b=rows[j]
    rows[i]=labels.map(t=>plus(scale(a[t],3n),scale(mul(phase,b[t]),4n)))
    rows[j]=labels.map(t=>minus(scale(b[t],3n),scale(mul(conj(phase),a[t]),4n)))
   }
   s*=5n
  }
  for(const i of labels)for(const j of labels)
   assert.deepEqual(sumc(rows.map(r=>mul(conj(r[i]),r[j]))),[i===j?s*s:0n,0n])
  return [rows,s]
}
function direct(N){
 const d=N.length,k=seq(d)
 let g=0n
 for(const x of k)for(const y of k){
   const array=k.flatMap(i=>k.map(j=>mul(N[i][j^y],N[j][i^x])))
   for(let t=1;t<array.length;t*=2)for(let i=0;i<array.length;i++)if(!(t&i)){
     const a=array[i],b=array[i^t]
     array[i]=plus(a,b);array[i^t]=minus(a,b)
   }
   g+=sum(array.map(z=>norm(z)**2n))
 }
 return g
}
function test(d,steps,weights,near,doDirect){
 const mu=weights.map(BigInt),base=prod(mu)
 assert(mu.every((x,i)=>x>0n&&(!i||mu[i-1]>=x)))
 if(near)assert(4n*prod(mu.slice(0,4))<=9n*prod(mu.slice(4)))
 else assert(mu.some(x=>mu.filter(y=>y===x).length>=6))
 const [V,s]=make(d,steps),S=s**8n
 const planes=new Map()
 for(const I of choose(seq(d),4).filter(isPlane)){
   const key=I.map(i=>i^I[0]).sort((a,b)=>a-b).join(",")
   if(!planes.has(key))planes.set(key,[])
   planes.get(key).push(I)
 }
 const t=sets.map(J=>prod(J.map(i=>mu[i])))
 const cb=sum(sets.map((I,i)=>isPlane(I)?t[i]**2n:0n))
 const columns=sets.map(J=>[...planes.values()].map(group=>sumc(group.map(I=>det(I.map(i=>J.map(j=>V[i][j])))))))
 const M=columns.map(a=>columns.map(b=>sumc(a.map((z,k)=>mul(conj(z),b[k])))))
 const m=M.map((row,i)=>row[i][0]),gap=14n*S-sum(m)
 const c=sum(m.map((v,i)=>v*t[i]**2n))
 const q=sum(M.map((row,i)=>sum(row.map((z,j)=>norm(z)*t[i]*t[j]))))
 assert(gap>=0n)
 if(near){
   assert(5n*(q-S*c)<=base*S*(70n*S-gap))
   assert(10n*(c-S*cb)<=base*gap)
 }else{
   assert(q-S*c<=base*S*(14n*S-gap))
   assert(c<=S*cb)
 }
 const spectral=7n*sum(mu.map(x=>x**4n))**2n-6n*sum(mu.map(x=>x**8n))
 const wanted=spectral+168n*cb+1344n*base
 const upper=spectral*S*S+96n*q+72n*c*S
 assert(upper<=wanted*S*S)
 if(!steps)assert.equal(upper,wanted*S*S)
 if(doDirect){
   const N=V.map(a=>V.map(b=>sumc(labels.map(i=>scale(mul(a[i],conj(b[i])),mu[i])))))
   const g=direct(N),d2=BigInt(d*d)
   assert(g<=upper*d2)
   if(!steps)assert.equal(g,wanted*S*S*d2)
 }
 return gap>0n
}
const near=[108,107,106,105,104,103,102,101],high=[105,29,4,4,4,4,4,4],mixed=[71,9,9,9,9,9,9,1],low=[52,52,52,52,52,52,8,1]
let count=0,strict=0,directCount=0
for(const params of [[8,0,near,true,true],[16,0,high,false,true],[16,3,near,true,true],[16,4,high,false,true],[16,5,mixed,false,false],[16,6,low,false,false],[16,3,[1,1,1,1,1,1,1,1],true,false],[16,4,[9,4,4,4,4,4,4,4],true,true]]){
 if(test(...params))strict++
 count++;if(params[4])directCount++
}
assert(strict>=4)
console.log(JSON.stringify({frames:count,directPauliSums:directCount,positiveLeakage:strict}))
