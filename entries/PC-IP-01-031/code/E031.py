"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

def cross(x, y, k):
    # Real amplitudes suffice for these tests. Ignoring the Pauli phase preserves absolute values.
    d = len(x)
    require(d == len(y) and d & (d - 1) == 0)
    return Q(sum(abs(sum((-1 if (z & i).bit_count() % 2 else 1) * x[i] * y[i ^ a]
                         for i in range(d))) ** (2 * k)
                 for a, z in product(range(d), repeat=2)), d)

def moment(x, k=2):
    return cross(x, x, k)

def cubes(x):
    return sum(x[i] * x[j] * x[l] * x[i ^ j ^ l] *
               x[i ^ a] * x[j ^ a] * x[l ^ a] * x[i ^ j ^ l ^ a]
               for a, i, j, l in product(range(len(x)), repeat=4))

# For each possible fourfold position verify the orthogonal projection identity for block averaging and check the resulting sorted fourth moment by a second formula.
x=[12,10,9,7,6,5,3,1]
for j in range(5):
 m=Q(sum(x[j:j+4]),4)
 v=x[:j]+[m]*4+x[j+4:]
 require(v==sorted(v,reverse=True))
 require(sum((a-b)**2 for a,b in zip(x,v))==sum(a*a-b*b for a,b in zip(x,v)))
 z=[int(4*t) for t in v]
 require(cubes(z)==moment(z))
print("Verified finite example 031")
