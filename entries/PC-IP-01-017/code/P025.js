"use strict"
const assert = require("node:assert/strict")
const I = BigInt
const totals = { laws: 0, adjacent: 0, endpoints: 0, envelopes: 0,
  matrices: 0, edgeTraces: 0, shapes: 0 }
function* sorted(count, largest, first = 0, prefix = []) {
  if (!count) { yield prefix; return }
  for (let i = first; i <= largest; i++)
    yield* sorted(count - 1, largest, i, [...prefix, i])
}
function masses(values, d) {
  let a = [1n]
  for (const value of values) {
    const p = I(value), b = new Array(a.length + 1).fill(0n)
    a.forEach((v, j) => { b[j] += (d - p) * v; b[j + 1] += p * v })
    a = b
  }
  return a
}
function choose(n, j) {
  let v = 1n
  for (let k = 1; k <= j; k++) v = v * I(n - k + 1) / I(k)
  return v
}
for (let n = 1; n <= 9; n++) {
  const d = 8n, scale = d ** I(n), dn = d * I(n)
  for (const x of sorted(n, Number(d))) {
    const s = I(x.reduce((a, b) => a + b, 0))
    if (s === 0n || s === dn) continue
    const v = x.reduce((a, b) => a + I(b) * (d - I(b)), 0n)
    const p = masses(x, d), k = Number(s / d), delta = s % d
    assert.equal(p.reduce((a, b) => a + b, 0n), scale)
    for (let j = 0; j < n; j++) {
      const left = p[j + 1] * I(j + 1) * (dn - s)
      const right = p[j] * s * I(n - j)
      const poiLeft = p[j + 1] * I(j + 1) * d
      if (I(j) * d >= s) { assert(left <= right); assert(poiLeft <= p[j] * s) }
      if (I(j + 1) * d <= s) { assert(left >= right); assert(poiLeft >= p[j] * s) }
      totals.adjacent++
    }
    if (delta) {
      assert(p[k + 1] * (dn - s) >= p[k] * delta * I(n - k))
      assert(p[k + 1] * I(k + 1) * (d - delta) <= p[k] * s)
    } else {
      const b = j => choose(n, j) * s ** I(j) * (dn - s) ** I(n - j)
      for (let j = 0; j <= n; j++) assert(p[j] * b(k) <= p[k] * b(j))
    }
    for (const a of p) assert(a * a * (d*d + 2n*v) <= scale*scale*d*d)
    assert(2n*v*I(k + 1)**2n*p[k + 1]**2n <= s*s*scale*scale)
    totals.laws++
  }
  for (let s = 1n; s < dn; s++) {
    const k = Number(s / d), delta = s % d
    if (!delta) continue
    const ld = d * I(n - k), hd = d * I(k + 1)
    const low = masses(Array(k).fill(ld).concat(Array(n - k).fill(delta)), ld)
    const high = masses(Array(k + 1).fill(s).concat(Array(n - k - 1).fill(0n)), hd)
    assert.equal(low[k + 1] * (dn - s), low[k] * delta * I(n - k))
    assert.equal(high[k + 1] * I(k + 1) * (d - delta), high[k] * s)
    totals.endpoints += 2
  }
}
const fair = masses([1, 1], 2n)
assert.equal(fair[1], 2n * fair[2])
assert(fair[0] < fair[1])

// Algebraic comparisons use a+b*sqrt(r), with integer coefficients.
function sign(a, b, r) {
  if (!b || !r) return a < 0n ? -1 : a > 0n ? 1 : 0
  if (b < 0n) return -sign(-a, -b, r)
  if (a >= 0n) return 1
  return sign(b*b*r - a*a, 0n, 0n)
}
function algebraicMass(params, den, r, j) {
  if (j < 0 || j > params.length) return [0n, 0n, 1n]
  let a = [[1n, 0n]]
  for (const [u, w] of params) {
    const b = Array.from({length:a.length + 1}, () => [0n, 0n])
    a.forEach(([f, g], k) => {
      const f1 = f*u + g*w*r, g1 = f*w + g*u
      b[k][0] += den*f - f1; b[k][1] += den*g - g1
      b[k+1][0] += f1; b[k+1][1] += g1
    })
    a = b
  }
  return [...a[j], den ** I(params.length)]
}
function envelopeWitness(n, d, s, sq, j, num, scale) {
  for (let t = 0; t <= n && I(t)*d*d <= sq; t++) {
    const L = s - I(t)*d, Q = sq - I(t)*d*d
    if (!Q && !L && (j === t ? scale : 0n) >= num) return true
    for (let h = 1; h+t <= n; h++) {
      const H = I(h)
      function reaches(params, den, r) {
        const [a,b,e] = algebraicMass(params, den, r, j-t)
        return sign(a*scale - num*e, b*scale, r) >= 0
      }
      if (L >= 0n && L <= H*d && L*L === H*Q &&
          reaches(Array(h).fill([L,0n]),H*d,0n)) return true
      for (let m = 1; m+h+t <= n; m++) {
        const M = I(m), D = (M+H)*Q - L*L
        if (D < 0n) continue
        const r = M*H*D, base = M*H*L, den = M*H*(M+H)*d
        if (sign(base,-H,r) < 0 || sign(den-base,-M,r) < 0) continue
        const params = Array(m).fill([base,-H]).concat(Array(h).fill([base,M]))
        if (reaches(params,den,r)) return true
      }
    }
  }
  return false
}
for (let n = 1; n <= 6; n++) for (const x of sorted(n, 4)) {
  const d = 4n, s = x.reduce((a,v) => a + I(v), 0n)
  if (!s || s === 4n*I(n)) continue
  const sq = x.reduce((a,v) => a + I(v)*I(v), 0n), p = masses(x,d)
  for (const j of new Set([Number(s/d), Number((s+d-1n)/d)])) {
    assert(envelopeWitness(n,d,s,sq,j,p[j],d**I(n)))
    totals.envelopes++
  }
}
function permanent(a) {
  const n = a.length, dp = Array(1 << n).fill(0n)
  dp[0] = 1n
  for (let mask = 0; mask < (1 << n)-1; mask++) {
    let row = 0
    for (let bits = mask; bits; bits &= bits-1) row++
    for (let j = 0; j < n; j++) if (!(mask & (1 << j)))
      dp[mask | (1 << j)] += dp[mask] * a[row][j]
  }
  return dp.at(-1)
}
const transpose = a => a[0].map((_,j) => a.map(row => row[j]))
const gram = a => a.map(u => a.map(v => u.reduce((s,x,j) => s+x*v[j],0n)))
for (let n = 2; n <= 7; n++) for (const x of sorted(n, 12)) {
  if (x.reduce((a,b) => a+b,0) !== 12) continue
  const a = x.map(v => [I((n-1)*v), ...Array(n-1).fill(I(12-v))])
  const bound = permanent(a) * I((n-1)*12)**I(n)
  assert(permanent(gram(a)) <= bound)
  const other = permanent(gram(transpose(a)))
  assert(other <= bound)
  assert.equal(other === bound, x.at(-1) === 12 || x.every(v => v === x[0]))
  totals.matrices++
}
const m3 = [[0n,1n,3n],[2n,1n,1n],[2n,2n,0n]]
assert.equal(permanent(m3),20n)
assert.equal(permanent(m3.map(row => [row[0],row[0],row[2]])),24n)
function rowPolynomial(t) {
  const rows = [[2+t,2-t,2],[2-t,2+t,2],[2,2,2]]
  let a = new Map([[0,1]])
  for (const row of rows) {
    const b = new Map()
    for (const [key,coef] of a) row.forEach((v,j) => {
      const i = key + 10**j
      b.set(i,(b.get(i) || 0) + v*coef)
    })
    a = b
  }
  return a
}
const w = [0,1,2].map(rowPolynomial)
for (const [k,v] of w[1]) assert.equal(4*v,3*w[0].get(k)+w[2].get(k))
assert([...w[0]].some(([k,v]) => v !== w[2].get(k)))
const d = 24
for (let a = 0; a <= 2*d; a++) for (let b = a; b <= 2*d; b++)
  for (let c = b; c <= 2*d; c++) {
    const scale = a+b+c-d
    if (scale <= 0) continue
    const clip = [a,b,c].map(z => Math.min(z,d))
    const length = clip.reduce((s,y,j) => s + Math.max(0,y+clip[(j+1)%3]-d),0)
    assert(length <= 2*scale-Math.min(scale,d))
    totals.edgeTraces++
  }
for (let a = 1; a < d; a++) for (let b = a+1; b < d; b++) {
  // Common denominator d*(d-a) for b/d and s=(d-b)/(d-a).
  const e = d*(d-a), B = b*(d-a), S = d*(d-b)
  const M = Math.max(B,S), low = Math.min(B,S)
  // Competing inner scales are (d-a)/d and 1-a*(d-b)/(b*(d-a)).
  const u = (d-a)*b*(d-a), v = d*(b*(d-a)-a*(d-b))
  assert.equal(Math.max(u,v)*M,(e-low)*d*b*(d-a))
  totals.shapes++
}
console.log(JSON.stringify(totals))
