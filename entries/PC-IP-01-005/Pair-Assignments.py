# SPDX-License-Identifier: MIT
"""Endpoint arithmetic and the two complementary-edge patterns in dimension six."""
from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

z = F(5,6)
assert 20*z-16 == F(2,3)
low, high = (20*z-17)/3, (20*z-16)/4
floor = z + low - (1-z)/3
assert floor == F(2,3) > (2-z)/2
assert 18-25*z/2-3*(1+3*z/2) == F(5,6) < 3*floor
assert 2-2*floor+2-2*z == 1 < 5*z/4
pairs = list(combinations(range(4),2))
count = 0
for edges in combinations(pairs,2):
    for w in product(range(-2,3),repeat=4):
        variation = sum(abs(w[i]-w[j]) for i,j in pairs if (i,j) not in edges)
        J = F(variation+sum(w)-sum(w[i]+w[j] for i,j in edges),2)
        bound = (sum(w)-3*J)/4
        if set(edges[0]).intersection(edges[1]):
            i, = set(edges[0]).intersection(edges[1])
            j, = set(range(4)).difference(*edges)
            away = [w[k] for k in range(4) if k != i]
            assert J == max(away)-min(away)+max(0,w[j]-w[i])
            assert w[i] >= bound and min(away) >= (sum(away)-2*J)/3
        else:
            assert J >= max(w)-min(w) and min(w) >= bound
        for i,j in edges:
            assert 2*J >= sum(w)-2*(w[i]+w[j])
        count += 1
for expected in (F(1,9),high):
    J = 2-2*floor
    triple = (z+min((z-3*J)/4,(z-1-2*J)/3))/3
    assert min(high,z/4,floor,triple) >= expected
    floor = z+low+expected
assert floor == F(8,9)
individual = floor-(2-z)/2
assert individual == F(11,36) > -low
assert -(2-z-individual)+low+2*high > -z
assert -(2-floor)+2*high > -z
assert F(1,2)+1/(2*(7+z)) == F(53,94)
print("Edge patterns and sample vectors", count)
print("Two-pair lower bound", floor, "individual lower bound", individual)
print("Excluded threshold", z, "scale", F(53,94))
