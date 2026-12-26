"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

# Independently compute permanents for three column classes at orders three and six by summing over permutations. These examples test both Gram orientations. They do not supply an asymptotic threshold.
def perm(A):
 return sum(prod(A[i][j] for i,j in enumerate(p)) for p in permutations(range(len(A))))
def gram(A):
 return [[sum(a*b for a,b in zip(r,s)) for s in A] for r in A]
for t in (1,2):
 A=[[Q(((3,1,0),(1,2,1),(0,1,3))[i//t][j//t],4*t) for j in range(3*t)] for i in range(3*t)]
 require(perm(A)>perm(gram(A)))
 require(perm(A)>perm(gram(list(zip(*A)))))

for n in range(2,6):
 for h in range(1,n):
  X=[[int((i+h)%n==j)-int(i==j) for j in range(n)] for i in range(n)]
  value=0
  for pi in permutations(range(n)):
   value+=sum(X[i][pi[i]]*X[j][pi[j]] for i,j in combinations(range(n),2))
  require(Q(value*n*n,factorial(n))==Q(n,2*(n-1))*sum(x*x for r in X for x in r))
print("Verified finite example 016")
