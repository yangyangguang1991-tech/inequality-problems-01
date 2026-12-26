"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check the count at and to both sides of every integer transition. Strict negativity excludes the zero itself.
for j in range(1,12):
 for e in (-Q(1,50),Q(0),Q(1,50)):
  x=j+e
  require(sum(k<x for k in range(1,15))==ceil(x)-1)
print("Verified finite example 004")
