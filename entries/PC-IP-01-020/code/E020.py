"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check the polar calculation on a regular nine-simplex. The second example tests a projection landing on the relative boundary, which fails the strict test.
U=[[10*int(i==j)-1 for i in range(10)] for j in range(10)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
require(all(sum(c)==0 for c in zip(*U)))
require(all(dot(u,v)<dot(u,u) for u in U for v in U if u!=v))
x=(1,0)
y=(1,1)
require(dot(x,y)==dot(x,x) and dot(y,y)>dot(x,x))
print("Verified finite example 020")
