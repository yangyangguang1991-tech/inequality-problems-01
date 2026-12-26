"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check the stationary-point identity for the arithmetic to harmonic ratio, then compare the maximum on a rational grid with the endpoint maximum.
w=(1,2,4)
def ratio(x):
 return sum(a*b for a,b in zip(w,x))*sum(Q(a,b) for a,b in zip(w,x))/49
# For orders 1 and -1, h=4 does not give rational stationary points in both assignments.
# Work with the squared radical comparisons through a lower-bound identity.
for p,q in ((1,2),(2,1)):
 A=p+q*4
 B=p+Q(q,4)
 for k in range(10,41):
  z=Q(k,10)
  require((A+4*z)*(B+4/z)-A*B-16==4*(A/z+B*z))
  require((A/z+B*z)**2>=4*A*B)
require(max(ratio(x) for x in product(range(1,5),repeat=3))==max(ratio(x) for x in product((1,4),repeat=3)))
print("Verified finite example 012")
