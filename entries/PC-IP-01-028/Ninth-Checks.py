# SPDX-License-Identifier: MIT
"""Small exact tests for Sections 15-18. No sampling of Haar frames."""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as F


def blocks():
    # The extreme v-allocations in a four-block compression.
    count = 0
    for u in product([F(j, 8) for j in range(9)], repeat=4):
        x = sum(u) / 4
        e = sum(a*b for a,b in combinations(u, 2))
        for i, h in enumerate(u):
            s = (4*x - h) / 3
            top = 3*s*s + 3*s*(1+h)/2
            assert e + (1-h)*3*s/2 <= top
            assert 6*x - top == 3*(1-s)*(2*s+h)/2 >= 0
            count += 1
    print('Pointwise four-block checks', count)


def coordinates():
    labels = range(16)
    planes = [sum(1 << k for k in J) for J in combinations(labels,4)
              if J[0]^J[1]^J[2]^J[3] == 0]
    cubes = [sum(1 << k for k in labels if (k & a).bit_count() % 2 == b)
             for a in range(1,16) for b in range(2)]
    assert len(planes) == 140 and len(set(cubes)) == 30
    totals = Counter()
    for row in combinations(labels,9):
        mask = sum(1 << i for i in row)
        fs = [u for u in planes if u & mask == u]
        inside = len(fs)
        outside = sum(u & mask == 0 for u in planes)
        n3 = sum(u & mask == u for u in cubes)
        assert inside == 7 + outside <= 14 and n3 <= 1
        if n3:
            assert inside == 14
        for i in row:
            bi = 1 << i
            assert sum(bool(u & bi) for u in fs) <= 7
        for i,j in combinations(row, 2):
            ij = (1 << i) | (1 << j)
            assert sum((u & ij) == ij for u in fs) <= 3
        totals[inside, n3] += 1
    assert sum(totals.values()) == 11440
    print('Coordinate nine-sets by internal planes and three-spaces', sorted(totals.items()))


def coefficients():
    # Compare the direct signed objective and expansion with a ninth weight.
    J4 = list(combinations(range(9),4))
    count = 0
    from math import prod
    for p in ((13,11,8,5,4,3,2,2),(7,7,7,7,4,4,4,1),
              (41,39,5,2,2,2,2,1),(9,7,6,6,6,4,3,3),
              (12,9,8,3,3,3,3,3),(1,)*8):
        l = p[7]
        t = [v-l for v in p]+[0]
        h,k,q = (p[i]-p[i+1] for i in range(3))
        s = max(h*q-17*t[4]*(t[5]-t[6]),0)
        delta = k*(h+k+q)
        lam = [((0,1), s+delta),((0,2),s)]
        assert s+delta <= 2*t[0]*t[1] and s <= t[0]*t[2]
        for ratio in (F(1,3), F(9,25), F(1,2), F(3,4), F(1)):
            a = list(p)+[l*ratio]
            def value(A, b):
                return (7*prod(b[j] for j in A)
                        -sum(c*prod(b[j] for j in A if j not in e)
                             for e,c in lam if all(j in A for j in e)))
            for J in J4:
                parts = [sum(l**(4-r)*value(A,t) for A in combinations(J,r))
                         for r in range(5)]
                assert min(parts) >= 0
                assert value(J,a) == (ratio if 8 in J else 1)*sum(parts)
                count += 1
    print('Signed coefficient identities',count)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required.')
    assert F(1,2)-F(9,25)==F(7,50)
    assert F(9,25)-F(1,3)==F(2,75)
    assert (F(18)-F(7)-F(7,3))**2>F(4*49,3)
    assert F(2,75)/(F(2,3)-F(2,75))==F(1,24)
    assert F(7,50)/F(2,75)==F(21,4)
    assert (F(55,3)-F(21,4))**2<9*F(58,3)
    assert F(55,3)**3>6048 and 4*F(55,3)**3>2*6048
    print('Gap constants verified')
    blocks()
    coordinates()
    coefficients()
