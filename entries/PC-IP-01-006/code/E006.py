"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Recompute the off-center obstruction using every sign and every marked coordinate. The strict margin concerns the local test only.
rows=[(-2,-2,-1),(1,2,-2),(2,-1,1),(-1,2,2)]
x=(2,7,1)
m=min(max(sum(Q(a*(16*b-c),32) for a,b,c in zip(r,s,x))-max(0,r[i]*s[i]-1) for r in rows) for s in product((-1,1),repeat=3) for i in range(3))
require(m==Q(17,16))

# The unshifted opposite offset need not fail. Check the perturbed optimum separately.
B=[tuple(Q(e,2) for e in r) for r in [(-2,-2,-1),(1,2,-2),(2,-1,1),(-1,2,2),(0,-1,0)]]
w=[0,0,0,Q(1,32),-Q(1,32)]
A=[(*r,z,-sum(Q(t,16)*u for t,u in zip((2,7,1),r))) for r,z in zip(B,w)]
require(all(sum(c)==0 for c in zip(*A)))
require(max(abs(x) for r in A for x in r)<=1)
require(max(-sum(r)-max(1,-2*r[0]) for r in A)==-Q(3,32))
eta=Q(1,2048)
A=[(*r[:4],r[4]-eta) for r in A]
require(sum(r[4] for r in A)==-5*eta and 32*(4+39)*eta<1)
require(max(abs(x) for r in A for x in r)<=1)
for t in (1,):
 for s in product((-1,1),repeat=4):
  for i in range(4):
   require(max(sum(x*y for x,y in zip(r,(*s,t)))-max(1,2*r[i]*s[i]) for r in A)>=Q(1,32)-eta)
print("Verified finite example 006")
