"use strict"
const assert = require("node:assert/strict")
const integer = BigInt

function gcd(a,b) {
  while (b) [a,b] = [b,a%b]
  return a < 0n ? -a : a
}
function frac(n,d=1n) {
  if(d<0n){n=-n;d=-d}
  assert(d>0n)
  const g=gcd(n,d)
  return [n/g,d/g]
}
const add=(a,b)=>frac(a[0]*b[1]+b[0]*a[1],a[1]*b[1])
const times=(a,b)=>frac(a[0]*b[0],a[1]*b[1])
const minus=(a,b)=>add(a,[-b[0],b[1]])
const over=(a,b)=>times(a,frac(b[1],b[0]))
const pow=(a,k)=>frac(a[0]**integer(k),a[1]**integer(k))
const less=(a,b)=>a[0]*b[1]<b[0]*a[1]
const one=[1n,1n], zero=[0n,1n]
function fact(n) {
  let a=1n
  for (let k=2; k<=n; k++) a*=integer(k)
  return a
}
const choose=(n,k)=>fact(n)/(fact(k)*fact(n-k))

// Sum of the positive Taylor series; the remaining terms have a geometric bound.
function expInterval(x,terms=128) {
  const [p,q]=x
  assert(p>=0n && p<q*integer(terms+2))
  let den=1n, numerator=1n, power=1n
  for (let k=1n; k<=integer(terms); k++) {
    power*=p
    den*=q*k
    numerator=numerator*q*k+power
  }
  const lo=frac(numerator,den)
  const tail=frac(power*p*integer(terms+2),
    den*integer(terms+1)*(q*integer(terms+2)-p))
  return [lo,add(lo,tail)]
}

// Machin's identity and the alternating series enclose pi.
function atanReciprocal(q){
  let sum=zero
  for(let j=0;j<=40;j++){
    const term=frac(1n,integer(2*j+1)*q**integer(2*j+1))
    sum=j%2?minus(sum,term):add(sum,term)
  }
  const next=frac(1n,83n*q**83n)
  return [minus(sum,next),sum]
}
const a5=atanReciprocal(5n),a239=atanReciprocal(239n)
const pi=[minus(times(frac(16n),a5[0]),times(frac(4n),a239[1])),
  minus(times(frac(16n),a5[1]),times(frac(4n),a239[0]))]
function bessel(v,order){
  let t=order?over(v,frac(2n)):one,sum=t
  for(let k=1;k<=24;k++){
    t=over(times(t,pow(v,2)),frac(integer(4*k*(k+order))))
    sum=add(sum,t)
  }
  return [sum,add(sum,over(t,frac(2000n)))]
}
const lo=frac(78997842n,100000000n),hi=frac(78997843n,100000000n)
function checkSign(v,positive){
  const a=bessel(v,0),b=bessel(v,1),u=times(frac(2n),v)
  if(positive)assert(less(times(u,a[1]),add(a[0],times(u,b[0]))))
  else assert(less(add(a[1],times(u,b[1])),times(u,a[0])))
}
checkSign(lo,true)
checkSign(hi,false)
const k2lo=over(times(times(times(frac(2n),pi[0]),lo),pow(bessel(lo,0)[0],2)),
  expInterval(times(frac(2n),hi),40)[1])
const k2hi=over(times(times(times(frac(2n),pi[1]),hi),pow(bessel(hi,0)[1],2)),
  expInterval(times(frac(2n),lo),40)[0])
assert(less(pow(frac(117516334n,100000000n),2),k2lo))
assert(less(k2hi,pow(frac(117516341n,100000000n),2)))
const slope=v=>over(one,times(frac(24n),v))
const lattice=v=>over(minus(times(frac(2n),v),one),times(frac(4n),pow(v,2)))
assert(less(frac(5274405n,100000000n),slope(hi)))
assert(less(slope(lo),frac(5274407n,100000000n)))
assert(less(frac(23232995n,100000000n),lattice(lo)))
assert(less(lattice(hi),frac(23232998n,100000000n)))

let meanTests=0
const q=frac(79n,200n),fair2=over(expInterval(one,40)[1],frac(2n))
for(const m of [8,16,32,64]){
  const M=frac(integer(m)),p=over(q,M),s=minus(one,p)
  for(const shift of [-1n,0n,1n]){
    const d=frac(shift,64n),lambda=add(M,d),a=add(q,d),v=add(times(q,s),a)
    let point=zero
    for(let j=0;j<=m;j++){
      const bin=times(frac(choose(m,j)),times(pow(p,j),pow(s,m-j)))
      point=add(point,times(bin,over(pow(a,j),frac(fact(j)))))
    }
    const scale=times(over(v,lambda),pow(over(times(frac(fact(m)),point),pow(lambda,m)),2))
    const exp=expInterval(times(frac(2n),minus(M,q)),480)
    assert(less(fair2,times(scale,exp[0])))
    assert(less(times(scale,exp[1]),k2lo))
    meanTests++
  }
}
console.log(JSON.stringify({root:"(0.78997842,0.78997843)",sharp:"(1.17516334,1.17516341)",
  endpointSlope:"(0.05274405,0.05274407)",lattice:"(0.23232995,0.23232998)",meanTests}))
