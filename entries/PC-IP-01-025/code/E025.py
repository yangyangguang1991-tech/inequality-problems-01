"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Exhaust balanced signs on the three-dimensional cube. Check the Fourier-tail relation and identify every equality case using rational correlation.
r=Q(2,3)
cube=list(product((-1,1),repeat=3))
for positive in combinations(range(8),4):
 f=[1 if i in positive else -1 for i in range(8)]
 w=[Q(0)]*4
 for d in range(4):
  for S in combinations(range(3),d):
   coef=Q(sum(y*prod(x[i] for i in S) for x,y in zip(cube,f)),8)
   w[d]+=coef**2
 require(sum(w)==1 and not w[0])
 loss=r*r-sum(a*r**(2*j) for j,a in enumerate(w))
 require(loss>=r*r*(1-r*r)*(w[2]+w[3]))
 signed=any(f==[s*x[i] for x in cube] for i in range(3) for s in (1,-1))
 require((loss==0)==signed)
print("Verified finite example 025")
