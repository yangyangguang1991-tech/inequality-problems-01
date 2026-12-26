# SPDX-License-Identifier: MIT
"""Small exact tests of the Pauli support and product saturation theorem."""
from itertools import product
from math import gcd
from random import Random


def mu(d, *lengths):
    if 0 in lengths:
        return 0
    return min(p * (1 + sum((n-1)//p for n in lengths))
               for p in (1 << k for k in range(d.bit_length())))


def binary():
    for d in (1, 2, 4, 8):
        sets = [set(i for i in range(d) if n >> i & 1) for n in range(1 << d)]
        for a, b in product(sets, repeat=2):
            assert len({i ^ j for i in a for j in b}) >= mu(d, len(a), len(b))
        print("All binary pairs", d, len(sets)**2)
    for d in (2, 4, 8, 16, 32):
        table = {(i,j): mu(d,i,j) for i,j in product(range(d+1),repeat=2)}
        for a,b,c in product(range(d+1), repeat=3):
            m = mu(d,a,b,c)
            assert m == table[table[a,b],c]
            assert {u ^ v for u in range(table[a,b]) for v in range(c)} == set(range(m))
            if m:
                assert table[a,b]+table[d-m+1,c] > d
            assert table[a,b]+table[d-m,c] <= d
        # All possible block dimensions, irrespective of realizability.
        for i,j,k,l in product(range(1+d//2), repeat=4):
            m0 = max(table[i,k], table[j,l])
            m1 = max(table[i,l], table[j,k])
            assert m0+m1 >= table[i+j,k+l]
        print("Rank reflection and block bounds", d, "OK")


def rank(vectors):
    # Eliminate with integer operations, normalizing by the content.
    pivots = {}
    for row in vectors:
        while any(row):
            i = next(j for j,x in enumerate(row) if x)
            if i not in pivots:
                pivots[i] = row
                break
            other = pivots[i]
            row = [a*other[i]-b*row[i] for a,b in zip(row,other)]
            g = gcd(*row)
            if g > 1:
                row = [x//g for x in row]
    return len(pivots)


def pauli(row, a, b):
    return [row[i ^ a] * (-1)**((i & b).bit_count()) for i in range(len(row))]


def check(d, U, V, W, exact):
    # Global phases do not change the tests of being zero or the rank.
    a,b,c = map(rank, (U,V,W))
    labels = [(x,y) for x,y in product(range(d), repeat=2)
              if any(sum(i*j for i,j in zip(u,pauli(v,x,y)))
                     for u in U for v in V)]
    r = rank(pauli(w,x,y) for x,y in labels for w in W)
    assert len(labels) >= d*mu(d,a,b) and r >= mu(d,a,b,c)
    if exact:
        assert len(labels) == d*mu(d,a,b) and r == mu(d,a,b,c)


def samples():
    rng = Random(37)
    for d in (2,4,8):
        basis = [[int(i == j) for i in range(d)] for j in range(d)]
        for a,b,c in product(range(1,d+1), repeat=3):
            check(d,basis[:a],basis[:b],basis[:c],True)
        for _ in range(80):
            spaces = [[[rng.randint(-2,2) for _ in range(d)]
                       for _ in range(rng.randint(1,d))] for _ in range(3)]
            check(d,*spaces,False)
        print("Coordinate triples and 80 integer samples", d, "OK")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    binary()
    samples()
