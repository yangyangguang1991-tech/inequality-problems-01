"use strict"
const assert=require("node:assert/strict")
const degreeLimit=20
const factorial=[1n]
for(let k=1;k<=4*degreeLimit;k++) factorial[k]=factorial[k-1]*BigInt(k)

function blockPermanent(a,rows,cols) {
  const order=[0,1,2].sort((i,j)=>cols[i]-cols[j])
  const [j0,j1,j2]=order, u=cols[j0], v=cols[j1], step=v+1
  let current=Array((u+1)*step).fill(0n)
  current[0]=1n
  let total=0
  for(let i=0;i<3;i++) for(let z=0;z<rows[i];z++) {
    const next=Array(current.length).fill(0n)
    for(let h=0;h<=Math.min(u,total);h++) for(let w=0;w<=Math.min(v,total-h);w++) {
      const idx=h*step+w,value=current[idx]
      if(!value)continue
      if(h<u)next[idx+step]+=value*a[i][j0]
      if(w<v)next[idx+1]+=value*a[i][j1]
      if(total-h-w<cols[j2])next[idx]+=value*a[i][j2]
    }
    total++
    current=next
  }
  return current.at(-1)*factorial[cols[0]]*factorial[cols[1]]*factorial[cols[2]]
}
function at(n,l,z,h,w,t) {
  const u=Math.max(l,h),v=n-Math.max(z,w),m=BigInt(u)+BigInt(v)*t,e=1n+t
  const rows=[l,z,n-l-z],cols=[h,w,n-h-w]
  const k=BigInt(rows[2]),b=BigInt(cols[2]),N=BigInt(n)
  const x=[k*e,0n,m-BigInt(l)*e],y=[b*e,0n,m-BigInt(h)*e]
  const a=x.map(X=>y.map(Y=>N*X*Y+m*(k*b*e-k*Y-b*X)))
  const d=k*b*m*(N*e-m)
  const gram=a.map(p=>a.map(q=>p.reduce((s,item,j)=>s+BigInt(cols[j])*item*q[j],0n)))
  return d**N*blockPermanent(a,rows,cols)-blockPermanent(gram,rows,rows)
}
function coefficients(values) {
  const diff=values.slice(),newton=[]
  for(let k=0;k<values.length;k++) {
    assert(diff[0]%factorial[k]===0n)
    newton.push(diff[0]/factorial[k])
    for(let j=1;j<values.length-k;j++)diff[j-1]=diff[j]-diff[j-1]
  }
  let poly=[newton.at(-1)]
  for(let k=newton.length-2;k>=0;k--) {
    const p=Array(poly.length+1).fill(0n)
    p[0]=newton[k]
    for(let j=0;j<poly.length;j++){p[j]-=BigInt(k)*poly[j];p[j+1]+=poly[j]}
    poly=p
  }
  return poly
}
const stats={orders:[],cases:0}
for(let n=3;n<=degreeLimit;n++) {
  const begin=stats.cases
  for(let l=1;l<n-1;l++)for(let z=l;z<n-l;z++)
    for(let h=1;h<n-1;h++)for(let w=1;w<n-h;w++) {
      if((l===z && h>w)||Math.max(l,h)+Math.max(z,w)>=n)continue
      const samples=Array.from({length:4*n+1},(_,i)=>at(n,l,z,h,w,BigInt(i)))
      const p=coefficients(samples)
      const test=BigInt(4*n+1)
      assert(p.reduceRight((sum,c)=>sum*test+c,0n)===at(n,l,z,h,w,test))
      assert(p.every(a=>a>=0n) && p.some(a=>a>0n))
      stats.cases++
    }
  stats.orders.push([n,stats.cases-begin])
}

function densePermanent(a){
  const dp=Array(1<<a.length).fill(0n)
  dp[0]=1n
  for(let mask=0;mask<dp.length-1;mask++){
    let row=0
    for(let t=mask;t;t&=t-1)row++
    for(let j=0;j<a.length;j++)if(!(mask&(1<<j)))
      dp[mask|(1<<j)]+=dp[mask]*a[row][j]
  }
  return dp.at(-1)
}
const transpose=a=>a[0].map((_,j)=>a.map(r=>r[j]))
const gramFull=a=>a.map(p=>a.map(q=>p.reduce((s,x,i)=>s+x*q[i],0n)))
let seed=19937
function digit(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed>>>16)%4}
function paired(n){const x=[];while(x.length+2<=n){const d=digit();x.push(d,-d)}if(x.length<n)x.push(0);return x}
stats.directMatrices=0
for(let n=3;n<=8;n++)for(let test=0;test<40;test++){
  let u=paired(n),v=paired(n)
  if(test===0)u=Array(n).fill(0)
  if(test===1 && n%2===0){u=Array.from({length:n},(_,j)=>j%2?3:-3);v=u.slice()}
  const both=test<20
  if(!both)v=[1,1,-2,...paired(n-3)]
  const a=u.map(x=>v.map(y=>BigInt(9+x*y))),N=BigInt(n),d=9n*N
  const p=densePermanent(a),g=densePermanent(gramFull(a))
  assert(N*N**N*g <= (2n*N-2n)*N**N*p*d**N-(N-2n)*factorial[n]*d**(2n*N))
  if(both){
    const eq=u.every(x=>x===0)||v.every(x=>x===0)||
      (u.every(x=>Math.abs(x)===3)&&v.every(x=>Math.abs(x)===3))
    for(const matrix of [a,transpose(a)]){
      const h=densePermanent(gramFull(matrix))
      assert(h<=p*d**N && (h===p*d**N)===eq)
    }
  }
  stats.directMatrices++
}

console.log(JSON.stringify(stats))
