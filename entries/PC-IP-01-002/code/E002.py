"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Reconstruct the quadratic Stirling formula at orders two to four, and independently multiply the binary parity series. Odd indices are included.
def choose(x,k):
 return prod(x-i for i in range(k))/factorial(k)
for l in range(2,5):
 st=[1]
 for j in range(l):
  st=[(st[i-1] if i else 0)-(j*st[i] if i<len(st) else 0) for i in range(len(st)+1)]
 for k in range(2*l,22):
  r=Q(0)
  for m in range(2*l,k+1,2):
   J=l+m-k
   if J<1: continue
   X=sum((-1 if j%2 else 1)*comb(2*l,l+j)*j**m for j in range(-l,l+1))
   r+=choose(J-Q(1,2),m)*st[J]*X
  z=r*4**(k-l)
  parity=sum(sum(v)==k for v in product((2,4,8,16),repeat=l))%2
  require(z>0 and z.denominator==1 and int(z)%2==parity)
print("Verified finite example 002")
