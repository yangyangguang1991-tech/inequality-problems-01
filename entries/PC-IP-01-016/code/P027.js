"use strict"
const assert = require("node:assert/strict")
const integer = BigInt

function gcd(a,b) {
  while (b) [a,b] = [b,a%b]
  return a < 0n ? -a : a
}
function frac(n,d=1n) {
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

let U=0n
for (let j=0; j<=24; j++) U+=choose(24,j)**2n * 59n**integer(2*(24-j))
const P=frac(U,60n**48n)
const c=frac(59n*(fact(24)*P[0])**2n,75n*24n**49n*P[1]**2n)
const exp48=expInterval(frac(48n))
assert(less(pow(frac(1166818n,1000000n),2),times(c,exp48[0])))
assert(less(times(c,exp48[1]),pow(frac(1166819n,1000000n),2)))
assert(less(one,times(times(frac(2n),c),expInterval(frac(47n))[0])))

function massPolynomial(probabilities) {
  let coeff=[one]
  for (const p of probabilities) {
    const next=Array(coeff.length+1).fill(zero), failure=minus(one,p)
    for (let h=0;h<coeff.length;h++) {
      next[h]=add(next[h],times(failure,coeff[h]))
      next[h+1]=add(next[h+1],times(p,coeff[h]))
    }
    coeff=next
  }
  return coeff
}
let centralChecks=0
for (const trials of [[1],[1,2],[1,2,3],[2,4,6],[4,6,9]]) {
  const ps=trials.map(p=>frac(integer(p),512n)), coeff=massPolynomial(ps)
  const mean=ps.reduce(add,zero), squares=ps.map(p=>pow(p,2)).reduce(add,zero)
  for (const a of [frac(1n),frac(7n,5n),frac(63n,32n),frac(4n),frac(101n,8n)]) {
    const lambda=add(a,mean), delta=over(squares,lambda)
    assert(!less(frac(1n,1200n),delta))
    const j0=Number(lambda[0]/lambda[1])
    for (const j of [j0,j0+1]) {
      let coeffAt=zero
      for (let h=0;h<=Math.min(j,ps.length);h++)
        coeffAt=add(coeffAt,times(coeff[h],over(pow(a,j-h),frac(fact(j-h)))))
      const ratioHi=times(expInterval(mean,22)[1],
        over(times(frac(fact(j)),coeffAt),pow(lambda,j)))
      assert(less(ratioHi,add(one,delta)))
      centralChecks++
    }
  }
}

// Exact lower bounds verifying that the large-mean limiting value is surpassed.
let interiorChecks=0
for (const [num,den] of [[1,8],[1,3],[1,2],[2,3],[3,4],[9,10],[19,20]]) {
  const p=frac(integer(num),integer(den)), failure=minus(one,p)
  let found=false
  for (let n=1;n<=40 && !found;n++) {
    const lambda=times(frac(integer(n)),p), j=Math.ceil(n*num/den)
    const bin=times(frac(choose(n,j)),times(pow(p,j),pow(failure,n-j)))
    const lower=over(times(times(bin,frac(fact(j))),expInterval(lambda,100)[0]),pow(lambda,j))
    found=less(one,times(failure,pow(lower,2)))
  }
  assert(found)
  interiorChecks++
}

// Independent enclosure of H(x) by the odd/even Taylor polynomials of the
// integral of exp(-x(1-cos t)). It uses neither I0 nor exp(x) in its series.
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
  return [frac(oddLo,scale),frac(upper,scale)]
}
let integralChecks=0
for (let k=1n;k<160n;k++) {
  const [lo,hi]=integralBounds(k,4n)
  assert(less(zero,lo) && less(lo,hi) && less(hi,one))
  assert(less(minus(hi,lo),frac(1n,10n**24n)))
  integralChecks++
}
console.log(JSON.stringify({exampleTrials:48,centralChecks,interiorChecks,integralChecks,
  normalizedDensityInterval:"(1.166818,1.166819)"}))
