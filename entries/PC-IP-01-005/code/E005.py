"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Test the product lifting step for the retained hull in three cut coordinates and one free coordinate. Each sampled point must lie in one translated inner hull.
corners=[c for c in product((0,1),repeat=4) if sum(c[:3])<3]
for x in product(range(7),repeat=4):
 if sum(x[:3])>12:continue
 def inside(c):
  y=[a-2*b for a,b in zip(x,c)]
  return min(y)>=0 and max(y)<=4 and sum(y[:3])<=8
 require(any(inside(c) for c in corners))
print("Verified finite example 005")
