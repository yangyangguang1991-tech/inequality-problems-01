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

# Compare dyadic staircase vectors with the single-sign perturbation. The strict loss in this example is separate from the asymptotic stability exponent.
for a in (2,3,5,9):
 x=[a]+[1]*7
 y=x[:-1]+[-1]
 for k in (2,3,4):
  require(moment(y,k)<moment(x,k))
print("Verified finite example 034")
