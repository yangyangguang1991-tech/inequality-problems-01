"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Enumerate negative caps on a rational barycentric grid. A second check verifies the finite positive approximation to the uniform cap measure.
for d in (2,3,4):
 for b in product(range(7),repeat=d+1):
  if 6<sum(b)<12:
   require(sum(max(0,x+y-6) for x,y in combinations(b,2))<=sum(b)-6)
  if sum(b)==6:
   require(sum(min(5,x) for x in b)>=6-d-1)

for n in range(4,11):
 H=n*(n-1)//2
 u=Q(H-n,2*n*(H+n))
 require(u*(H*(1-n*u)/(1+n*u)-n)==Q((H-n)**2,2*n*(3*H+n)))
 if n==4:require(Q((H-n)**2,2*n*(3*H+n))==Q(1,44))
for b in product(range(7),repeat=5):
 if 12<=sum(b)<=18:
  require(sum(max(0,i+j-6) for i,j in combinations(b,2))<=2*(sum(b)-6)-6)
print("Verified finite example 008")
