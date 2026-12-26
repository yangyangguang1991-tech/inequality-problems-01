"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Square the rational enclosures and compare the density bounds without floating-point conversion. The separate P116 program is needed for the actual computer-assisted certificate.
a=Q(10480871674,10**10)
b=Q(10480871678,10**10)
require(Q(109848,100000)<a*a<b*b<Q(1159606,10**6))
require(719*2**10==736256)
print("Verified finite example 021")
