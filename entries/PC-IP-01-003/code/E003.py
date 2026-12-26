"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# At the moment threshold use the square-root generator and test all forward differences up to order twelve with the alternating sign convention.
a=Q(1,2)
v=[Q(1)]
for i in range(1,13):v.append(v[-1]*(i-a)/(i+1))
w=[sum(v[i]*v[j-i] for i in range(j+1)) for j in range(13)]
while w:
 require(min(w)>=0)
 w=[a-b for a,b in zip(w,w[1:])]
print("Verified finite example 003")
