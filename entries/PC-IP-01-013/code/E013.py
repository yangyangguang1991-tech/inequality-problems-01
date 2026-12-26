"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Compare the integer rule against every rational probability vector of denominator twelve in dimensions two through four.
for n in range(2,5):
 B=1-Q(1,n)
 for y in product(range(13),repeat=n):
  if sum(y)!=12 or max(y)==12:continue
  t=sum(abs(Q(a,12)-Q(1,n)) for a in y)/2
  if not t:continue
  k=min((i for i in range(1,n) if n-i>=n*t and B*i>t),key=lambda i:abs(i-Q(n,2)-t/B))
  require(sum(Q(a,12-a) for a in y)-Q(n,n-1)>=n*t*t/(B*(B*k-t)*(B*(n-k)+t)))
print("Verified finite example 013")
