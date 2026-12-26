"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check sharpness for matching trace pairs. Use diagonal contractions with rational traces and compute the four-linear XOR sum without a Pauli transform.
for p in (1,2,4,8):
 for j in range(17):
  r=Q(j,2)
  m=int(r/p)
  u=r-m*p
  b=[min(1,max(0,r-t)) for t in range(8)]
  v=sum(b[x]*b[x^i^k] for x,i,k in product(range(8),range(p),range(p)))
  require(v==p*(m*p*p+u*u))

for nums in product(range(1,10),repeat=3):
 for p in [1,2,4,8]:
  count=(sum(ceil(Q(x,2*p)) for x in nums)-2)*p
  if count<=8:
   require(all((i^j^k)<count for i,j,k in product(*(range(ceil(Q(x,2))) for x in nums))))
print("Verified finite example 037")
