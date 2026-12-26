"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# On two gaps the Dirichlet quotient is exactly half the interior weight. Verify the two affine branches of the perturbation bound on either side of their intersection.
for h,M in product(range(1,10),range(2,8)):
 g=Q(h,2)
 for x in (-2,-1,1,2):
  require(Q(h*x*x,2*x*x)==g)
 for t in range(1,20):
  e=g*Q(t,5)
  require(min(e/2,M*g-(M-1)*e/2)<=g)
  if e==2*g:require(M*g-(M-1)*e/2==g)
print("Verified finite example 015")
