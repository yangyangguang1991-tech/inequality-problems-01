"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check the order-one quadratic generator directly. Its exact weight is the sum of a positive geometric series, including at the first site.
for n in range(1,20):
 exact=2-Q(2*n+1,2*n)-Q(2*n-2,2*n-1)
 require(exact==Q(1,4*n*n)/(1-Q(1,2*n)))
print("Verified finite example 001")
