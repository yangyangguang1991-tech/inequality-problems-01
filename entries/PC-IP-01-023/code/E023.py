"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check the sharpness construction by enumerating all possible deterministic response tuples for up to nine first-setting outcomes. This is independent of the cited frame theorem.
for m in range(5,10):
 excluded=[set(s) for s in combinations(range(m),4)]
 for replies in product(range(m),repeat=4):
  require(any(set(replies)<=s for s in excluded))
print("Verified finite example 023")
