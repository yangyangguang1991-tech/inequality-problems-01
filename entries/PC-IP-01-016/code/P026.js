"use strict"
const assert = require("node:assert/strict")
const I = BigInt
const unit = 1n << 160n
const ceilDiv = (a,b) => (a+b-1n)/b
const lt = (a,b) => a[0]*b[1] < b[0]*a[1]
const cnt = {tailBessel:0,tailLarge:0,largeIntervals:0,besselIntervals:0,
  smallPairs:0,edgeBounds:0,boxBessel:0,exactCollisions:0,matrices:0}
function choose(n,k) {
  let b = 1n
  for (let j=1; j<=k; j++) b = b*I(n-j+1)/I(j)
  return b
}
function central(r,s) {
  return [choose(r+s,r)*I(r)**I(r)*I(s)**I(s), I(r+s)**I(r+s)]
}
function variance(r,s,m,n) {
  const a=I(r)*I(s), b=I(r+s), M=I(m), N=I(n)
  return [2n*a*b*M*N-a*a*(M+N),b*b*M*N]
}
// All series arithmetic is directed outwards at grid spacing 2^-160.
function positiveUpperH(x) {
  const [a,b]=x
  assert(0n<=a && a<40n*b)
  let t=unit, sum=t
  for (let k=1n; k<=96n; k++) {
    t=ceilDiv(t*a*a,4n*b*b*k*k)
    sum+=t
  }
  sum+=ceilDiv(t,15n)
  let u=unit, exponential=u
  for (let k=1n; k<=160n; k++) {
    u=u*a/(b*k)
    exponential+=u
  }
  return [sum,exponential]
}
function integralBounds(num,den) {
  const scale=1n<<256n
  let lower=scale, upper=scale, lo=scale, hi=scale, oddLo=0n
  for (let k=1n;k<=300n;k++) {
    const p=num*(2n*k-1n), q=den*k*k
    lo=lo*p/q
    hi=(hi*p+q-1n)/q
    if (k%2n) { lower-=hi; upper-=lo }
    else { lower+=lo; upper+=hi }
    if (k===299n) oddLo=lower
  }
  return [[oddLo,scale],[upper,scale]]
}
function upperH(x) {
  const first=positiveUpperH(x), [lo,hi]=integralBounds(x[0],x[1])
  assert(lt(lo,first))
  return lt(first,hi) ? hi : first
}
function lowerPoisson(r) {
  assert(r<=20)
  let t=unit, e=t, f=1n
  for (let k=1n; k<=160n; k++) {
    t=ceilDiv(t*I(r),k)
    e+=t
    if (k<=I(r)) f*=k
  }
  e+=ceilDiv(t,7n)
  return [I(r)**I(r)*unit, f*e]
}
function collision(r,s,m,n) {
  const a=I(r)*I(s), b=I(r+s), u=I(m)*b, w=I(n)*b
  let num=0n
  for (let k=0; k<=Math.min(m,n); k++) {
    num+=choose(m,k)*choose(n,k)*a**I(2*k)*(u-a)**I(m-k)*(w-a)**I(n-k)
  }
  return [num,u**I(m)*w**I(n)]
}
const hAt=(r,s,m,n)=>upperH(variance(r,s,m,n))
const mStart=(r,s)=>r===1 ? Math.max(3,s+1) : r+1
const nStart=(r,s)=>r===1 ? Math.max(3,s+1) : s+1
function cover(r,lo,hi) {
  if (r*lo>=20*(r+lo)) { cnt.largeIntervals++; return }
  const m0=mStart(r,lo), n0=nStart(r,lo), target=central(r,hi)
  if (lt(hAt(r,lo,m0,n0),target)) { cnt.besselIntervals++; return }
  if (lo<hi) {
    const mid=Math.floor((lo+hi)/2)
    cover(r,lo,mid)
    cover(r,mid+1,hi)
    return
  }
  const s=lo
  cnt.smallPairs++
  assert(lt(hAt(r,s,m0+4,n0),target))
  assert(lt(hAt(r,s,m0,n0+4),target))
  cnt.edgeBounds+=2
  for (let m=m0;m<m0+4;m++) for (let n=n0;n<n0+4;n++) {
    if (lt(hAt(r,s,m,n),target)) { cnt.boxBessel++; continue }
    assert(lt(collision(r,s,m,n),target))
    cnt.exactCollisions++
  }
}
for (let r=1;r<40;r++) {
  const s=1024
  if (r*s>=20*(r+s)) cnt.tailLarge++
  else {
    assert(lt(hAt(r,s,r+1,s+1),lowerPoisson(r)))
    cnt.tailBessel++
  }
  cover(r,r,s-1)
}
assert(lt(collision(1,1,1,5),collision(1,1,2,5)))

function* sorted(n,d,min=0,head=[]) {
  if (!n) { yield head; return }
  for (let i=min;i<=d;i++) yield* sorted(n-1,d,i,[...head,i])
}
const trans=a=>a[0].map((_,j)=>a.map(row=>row[j]))
const gram=a=>a.map(u=>a.map(v=>u.reduce((s,x,i)=>s+x*v[i],0n)))
function permanent(a) {
  const d=Array(1<<a.length).fill(0n)
  d[0]=1n
  for (let mask=0;mask<d.length-1;mask++) {
    let row=0
    for (let x=mask;x;x&=x-1) row++
    for (let j=0;j<a.length;j++) if (!(mask & (1<<j)))
      d[mask|(1<<j)]+=d[mask]*a[row][j]
  }
  return d.at(-1)
}
for (let n=2;n<=8;n++) for (const x of sorted(n,4)) {
  const m=x.reduce((s,y)=>s+y,0)/4, h=n-m
  if (!Number.isInteger(m) || !m || !h) continue
  const a=x.map(y=>[...Array(m).fill(I(h*y)),...Array(h).fill(I(m*(4-y)))])
  const bound=permanent(a)*I(4*m*h)**I(n)
  const equality=x.every(y=>y===x[0]) || x.every(y=>y===0 || y===4)
  for (const z of [a,trans(a)]) {
    const g=permanent(gram(z))
    assert(g<=bound)
    assert.equal(g===bound,equality)
  }
  cnt.matrices++
}
console.log(JSON.stringify(cnt))
