"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Check a matrix whose smaller eigenvalue has a larger algebraic conjugate. A separate polynomial in the resultant calculation must be the minimal polynomial of the candidate radius.
# The matrix has rows (2,1) and (1,3). Evaluate the two characteristic roots by rational isolating intervals.
def p(x):return x*x-5*x+5
require(p(1)>0>p(2) and p(3)<0<p(4))
require(all(p(i)!=0 for i in (1,-1,5,-5)))
for m in range(3,10):
 require(1-prod(1-Q(i,m) for i in range(3))<=Q(3,m))

# The old matrix [[0,3],[1,0]] has radius sqrt(3).
# Group sizes two and one suffice for the weak inequalities at r=2.
C=((0,0,2),(0,0,1),(1,1,0))
B=((0,3),(1,0))
L=((1,1,0),(0,0,1))
require(all(sum(r)<=2 for r in C))
for i,j in product(range(2),range(3)):
 require(sum(L[i][u]*C[u][j] for u in range(3))==sum(B[i][u]*L[u][j] for u in range(2)))
print("Verified finite example 018")
