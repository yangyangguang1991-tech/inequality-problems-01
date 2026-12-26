"use strict"
const assert=require("node:assert/strict")
const abs=x=>x<0n?-x:x,min=(x,y)=>x>y?y:x,max=(x,y)=>x>y?x:y
const K=672n
function flats(n){
 const seen=new Set()
 for(let x=0;x<n;x++){
  let todo=[1<<x]
  while(todo.length){
   let u=todo.pop()
   if(seen.has(u))continue
   seen.add(u)
   const a=Array.from({length:n},(_,i)=>i).filter(i=>u>>i&1)
   for(let i=0;i<n;i++)if(!(u>>i&1))todo.push(a.reduce((v,j)=>v|1<<(j^x^i),u))
  }
 }
 return [...seen].map(u=>Array.from({length:n},(_,i)=>i).filter(i=>u>>i&1))
}
let laws=0, checks=0,positive=0,terminal=0,major=0,minor=0,sharp=0
const rows=[]
for(let n of [4,8]){
 const spaces=flats(n)
 for(let L of [4,8])if(L<=n){
  let start=laws
  const f=K/BigInt(L)
  function test(p,tight=false){
   laws++
   assert.equal(p.reduce((x,y)=>x+y,0n),K)
   const cap={}
   for(let A of spaces){
    const mass=A.reduce((s,x)=>s+p[x],0n)
    cap[A.length]=max(cap[A.length]||0n,mass)
   }
   let b=K/3n
   for(let i=1;i<L;i*=2){
    let num=(K-cap[i])*BigInt(L),den=BigInt(L-i)
    b=min(b,num/den)
   }
   const e=K-cap[L],t=K-cap[1],y=K-b,r=K-2n*t
   const d=t*K-(K-f)*b
   assert(d>=0n)
   if(b)positive++
   if(t<=K/2n)major++
   if(t>=K/2n)minor++
   const W=p.slice()
   for(let k=1;k<n;k*=2)for(let x=0;x<n;x++)if(!(x&k)){
    let a=W[x],c=W[x+k];W[x]=a+c;W[x+k]=a-c
   }
   for(let m=1n;m<=12n;m++){
    const M=K**m
    const gap=f*M+(K-f)*y**m-(K/BigInt(n))*W.reduce((s,w)=>s+abs(w)**m,0n)
    assert(gap>=0n)
    if(tight){assert.equal(gap,0n);sharp++}
    if(t<=K/2n){
     let S=0n
     for(let i=0n;i<m;i++)S+=r**i*y**(m-1n-i)
     assert(gap>=d*S)
    }
    if(t>=K/2n)assert(gap>=((K-f)*y-(3n*K/4n-f)*K)*y**(m-1n))
    if(m>=2n){
     const cost=min(e,K/4n)*(f*K**(m-1n)-(K-f)*y**(m-1n))
     if(cost>0n)terminal++
     assert(gap>=cost)
    }
    checks++
   }
  }
  function walk(left,p){
   if(p.length===n-1){test([...p,BigInt(left)*K/8n]);return}
   for(let i=0;i<=left;i++)walk(left-i,[...p,BigInt(i)*K/8n])
  }
  walk(8,[])
  test(Array.from({length:n},(_,i)=>i<L?f/4n+(i===0?3n*K/4n:0n):0n),true)
  rows.push({n,L,laws:laws-start,spaces:spaces.length})
 }
}
console.log(JSON.stringify({laws,checks,positive,terminal,major,minor,sharp,rows}))
