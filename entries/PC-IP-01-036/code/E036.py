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

# Split every drop of a sorted list among three lists and check exact reconstruction. Each group still needs its own admissibility test.
x=[16,11,10,9,7,7,3,2]
v=[[0]*8 for j in range(3)]
for i,(a,b) in enumerate(zip(x,x[1:]+[0])):
 for j in range(i+1):v[i%3][j]+=a-b
require([sum(col) for col in zip(*v)]==x)
require(all(y==sorted(y,reverse=True) for y in v))
require(cubes(x)==moment(x))
print("Verified finite example 036")
