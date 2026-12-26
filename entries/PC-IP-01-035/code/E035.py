"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Test the two-level projection error at every nontrivial drop on sixteen labels. This identity applies before the comparison hypotheses are checked.
x=[(16-i)**2 for i in range(16)]
for m in range(1,16):
 s=sum(x[:m])
 t=sum(x[m:])
 v=[Q(s,m)]*m+[Q(t,16-m)]*(16-m)
 require(sum((a-b)**2 for a,b in zip(x,v))==sum(a*a for a in x)-Q(s*s,m)-Q(t*t,16-m))
print("Verified finite example 035")
