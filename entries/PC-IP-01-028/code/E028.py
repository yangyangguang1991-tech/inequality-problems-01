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

# Test the mixed-list Cauchy bound directly on signed vector pairs. The eighth-root norm proof uses the inequality on arbitrary complex vectors.
for a,b in product(range(-3,4),repeat=2):
 x=[1,-1,2,a]
 y=[b,3,0,-2]
 for k in (2,3):
  require(cross(x,y,k)**2<=moment(x,k)*moment(y,k))
print("Verified finite example 028")
