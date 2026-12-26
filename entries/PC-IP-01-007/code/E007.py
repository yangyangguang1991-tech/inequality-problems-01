"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check balanced reciprocal minimization by enumerating all small compositions. This is the discrete minimization after the geometric reduction.
def compositions(n,k):
 if k==1:
  yield (n,)
 else:
  for a in range(1,n-k+2):
   for v in compositions(n-a,k-1):yield (a,)+v
for n in range(4,15):
 for k in range(1,5):
  s,r=divmod(n,k)
  require(min(sum(Q(1,i) for i in c) for c in compositions(n,k))==Q(k-r,s)+Q(r,s+1))
require(1-1/(4-2+Q(1,2)+Q(1,2))==Q(2,3))
print("Verified finite example 007")
