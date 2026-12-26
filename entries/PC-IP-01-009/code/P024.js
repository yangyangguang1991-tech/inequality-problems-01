"use strict";

function requireTrue(value, message) {
  if (!value) throw new Error(message);
}
function factorial(n) {
  let value = 1n;
  for (let k = 2; k <= n; k++) value *= BigInt(k);
  return value;
}
function choose(n, j) {
  return factorial(n) / (factorial(j) * factorial(n - j));
}
function centralSpline(n) {
  let previous = [1n, 1n, 0n];
  for (let m = 2; m <= n; m++) {
    const next = [];
    for (let k = 0; k <= 2 * m; k++) {
      next.push(BigInt(k) * (previous[k] || 0n) +
        BigInt(2 * m - k) * (previous[k - 2] || 0n));
    }
    previous = next;
  }
  return previous[n];
}
function lowerDecimal(p, q) {
  const value = p * 10000n / q;
  return String(value / 10000n) + "." + String(value % 10000n).padStart(4, "0");
}
function volumeBounds(n) {
  const den = BigInt(n) ** BigInt(n - 1);
  let num = 0n;
  for (let j = 0; 2 * j < n; j++) {
    const sign = j % 2 === 0 ? 1n : -1n;
    num += sign * choose(n, j) * BigInt(n - 2 * j) ** BigInt(n - 1);
  }
  requireTrue(num === centralSpline(n), "spline or inclusion-exclusion");
  const h = choose(n, 2);
  const f = BigInt(n - 2) ** BigInt(n - 2);
  const difference = num * f - factorial(n - 1) * den;
  const combined = den * f + h * (difference > 0n ? difference : 0n);
  return {exceedsEdges: den > h * num, volume: lowerDecimal(den, num),
    combined: lowerDecimal(combined, num * f)};
}
function torusCells() {
  const missed = [];
  function inside(value) {
    const mod = ((value % 28) + 28) % 28;
    return mod > 0 && mod < 14;
  }
  for (let x = 0; x < 28; x++) for (let y = 0; y < 28; y++) {
    let count = 0, withoutFirst = 0;
    for (let j = 0; j < 7; j++) {
      if (inside(x - 4*j) && inside(y - 8*j)) {
        count++;
        if (j > 0) withoutFirst++;
      }
    }
    requireTrue(count > 0, "seven open boxes");
    if (withoutFirst === 0) missed.push([x, y]);
  }
  const extent = [0, 1].map(k => {
    const values = missed.map(p => p[k]);
    return [Math.min(...values), Math.max(...values)];
  });
  return [missed.length, extent];
}
function directionCheck() {
  const phases = [[-1, 0, 1]];
  for (let p = -16; p <= 16; p++) phases.push([16-p*p, 8*p, 16+p*p]);
  let tests = 0;
  for (const u of phases) for (const v of phases) {
    const first = 10 * Math.abs(u[1]) * v[2] + u[2] * v[0];
    const second = 10 * Math.abs(v[1]) - v[0];
    requireTrue(first > 0 || second > 0, "mixed phase not illuminated");
    tests++;
  }
  return tests;
}
function truncationGrid(n, central, translations, weights) {
  const counts = Array(translations.length + 1).fill(0);
  function descend(coordinates, remaining) {
    if (coordinates.length < weights.length) {
      for (let k = 0; k <= remaining; k++) descend([...coordinates, k], remaining-k);
      return;
    }
    const total = n - remaining;
    const form = coordinates.reduce((a, x, i) => a + x*weights[i], 0);
    if (form < 2*n) return;
    if (total <= central && form >= 2*central) { counts[0]++; return; }
    for (let i = 0; i < weights.length; i++) {
      const delta = translations[i];
      if (coordinates[i] >= delta && total-delta <= n-delta &&
          form-weights[i]*delta >= 2*(n-delta)) { counts[i+1]++; return; }
    }
    throw new Error("uncovered grid point");
  }
  descend([], n);
  return counts;
}
let first = null;
for (let d = 2; d <= 60; d++) {
  const result = volumeBounds(d+1);
  if (first === null && result.exceedsEdges) first = d;
  if ([4, 18, 20, 30].includes(d)) console.log("d", d, result.volume, result.combined);
}
console.log("first volume > edge", first);
console.log("torus", JSON.stringify(torusCells()), "paired phases", directionCheck());
console.log("quadrilateral grid", truncationGrid(60, 56, [8,48], [8,3]));
console.log("3D truncation grid", truncationGrid(24, 20, [2,6,12], [8,4,3]));

function permanent(matrix) {
  const n = matrix.length, all = (1 << n) - 1;
  const sums = Array(all + 1).fill(0n);
  sums[0] = 1n;
  for (let mask = 0; mask < all; mask++) {
    const row = mask.toString(2).replace(/0/g, "").length;
    for (let col = 0; col < n; col++) {
      const bit = 1 << col;
      if (!(mask & bit)) sums[mask | bit] += sums[mask] * matrix[row][col];
    }
  }
  return sums[all];
}
function gram(matrix) {
  return matrix.map(row => matrix.map(other =>
    row.reduce((sum, value, j) => sum + value*other[j], 0n)));
}
function lucasTrace(n, a, p) {
  let old = 2n, value = a;
  for (let k = 2; k <= n; k++) [old, value] = [value, a*value+p*p*old];
  return value;
}
function cycleTests() {
  let checked = 0;
  for (let n = 2; n <= 10; n++) {
    const H = lucasTrace(n, 2n, 1n) + 2n;
    for (let b = 0n; b <= 6n; b++) {
      const a = 6n-b, p = a*b;
      const matrix = Array.from({length:n}, (_,i) => Array.from({length:n}, (_,j) =>
        i === j ? a : (i+1)%n === j ? b : 0n));
      const top = permanent(matrix), bottom = permanent(gram(matrix));
      requireTrue(top === a**BigInt(n)+b**BigInt(n), "cycle permanent");
      requireTrue(bottom === lucasTrace(n, a*a+b*b, p)+2n*p**BigInt(n),
        "cycle Gram permanent");
      const gap = H*top*top-4n*bottom;
      requireTrue(gap >= 0n && (gap === 0n) === (a === b), "sharp coefficient");
      const reflected = matrix.map((_,i) => matrix[(n-i)%n]);
      requireTrue(reflected.every((row,i) => row.every((v,j) => v === reflected[j][i])),
        "symmetric extremizer construction");
      checked++;
    }
  }
  return checked;
}
console.log("cycle matrix pairs", cycleTests());
