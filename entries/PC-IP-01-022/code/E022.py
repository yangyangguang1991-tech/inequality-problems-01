"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Exhaust all permutations at dimension six for the rank-one reflection. Use repeated rows or a singular principal block to find a vanishing minor.
for p in permutations(range(6)):
 def singular(I):
  J=set(p[i] for i in I)
  return len(set(I)-J)>=2 or (set(I)==J and len(I)==3)
 require(any(singular(I) for k in (2,3) for I in combinations(range(6),k)))
print("Verified finite example 022")
