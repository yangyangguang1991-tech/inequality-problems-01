"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# For all interior moment pairs on a small rational grid verify that both two-point laws have exactly the specified moments. Boundary laws follow by taking constant or Bernoulli variables.
for i in range(1,12):
 v=Q(i,12)
 for j in range(1,10):
  s=v*v+(v-v*v)*Q(j,10)
  b=s/v
  a=(v-s)/(1-v)
  for x,y in ((0,b),(a,1)):
   w=(v-x)/(y-x)
   require(0<w<1 and x*(1-w)+y*w==v and x*x*(1-w)+y*y*w==s)
print("Verified finite example 011")
