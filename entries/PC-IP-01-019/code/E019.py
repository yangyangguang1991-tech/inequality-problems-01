"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Generate band angles for every integer partition of up to twelve sheets and recover all multiplicities by odd-divisor inversion. No trigonometric rounding is used.
def partitions(n,m):
 if n==0:yield ()
 for i in range(1,min(n,m)+1):
  for p in partitions(n-i,i):yield (i,)+p
for n in range(1,13):
 for p in partitions(n,n):
  angles=[Q(2*j-1,2*k) for k in p for j in range(1,k+1)]
  a={}
  for k in range(n,0,-1):
   a[k]=angles.count(Q(1,2*k))-sum(a[i] for i in range(3*k,n+1,2*k))
   require(a[k]==p.count(k))
print("Verified finite example 019")
