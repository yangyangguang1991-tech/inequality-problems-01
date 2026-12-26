"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Verify the convolution deficit by direct subtraction. Test the equality direction of the sharp quadratic remainder separately.
for a,b in product(range(1,10),repeat=2):
 t=Q(a,a+b)
 for u,v in [(t/4,(1-t)/4),(Q(1,4),Q(-2,5))]:
  loss=u*u+v*v-(t*u+(1-t)*v)**2
  require(loss==2*t*(1-t)*(u*u+v*v)+((1-t)*u-t*v)**2)
  if u==t/4:require(loss==2*t*(1-t)*(u*u+v*v))
print("Verified finite example 014")
