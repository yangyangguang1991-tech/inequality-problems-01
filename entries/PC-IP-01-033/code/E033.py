"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check the commutator identity for a non-diagonal rational state using a diagonal Pauli. Pinching changes the state by half the commutator norm.
M=[[4,1,1,0],[1,4,0,1],[1,0,3,1],[0,1,1,2]]
s=[1,1,-1,-1]
a=b=Q(0)
for i,j in product(range(4),repeat=2):
 t=Q(M[i][j],13)
 pin=t*(1+s[i]*s[j])/2
 a+=(pin-t)**2
 b+=((s[i]-s[j])*t)**2
 require(s[i]==s[j] or pin==0)
require(4*a==b and b>0)
print("Verified finite example 033")
