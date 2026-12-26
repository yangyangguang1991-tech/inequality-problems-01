"""Independent finite test. Run with Python 3.10 or later."""
# SPDX-License-Identifier: MIT
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod, factorial, ceil, comb

def require(condition):
    if not condition:
        raise ArithmeticError("Comparison failed")

def cross(x, y, k):
    # Real amplitudes suffice for these tests. Ignoring the Pauli phase preserves absolute values.
    d = len(x)
    require(d == len(y) and d & (d - 1) == 0)
    return Q(sum(abs(sum((-1 if (z & i).bit_count() % 2 else 1) * x[i] * y[i ^ a]
                         for i in range(d))) ** (2 * k)
                 for a, z in product(range(d), repeat=2)), d)

def moment(x, k=2):
    return cross(x, x, k)

def cubes(x):
    return sum(x[i] * x[j] * x[l] * x[i ^ j ^ l] *
               x[i ^ a] * x[j ^ a] * x[l ^ a] * x[i ^ j ^ l ^ a]
               for a, i, j, l in product(range(len(x)), repeat=4))

# Check projection loss and two moment evaluations on an eleven-label one-register example. This tests the support calculation only.
x=[4,3,2,1,2,3,4,5,1,1,-1,0,0,0,0,0]
y=x[:10]+[0]*6
norm=sum(a*a for a in x)
mass=sum(a*a for a in y)
require(norm-mass==1 and sum(a*b for a,b in zip(x,y))==mass)
require(sum(a!=0 for a in x)==11)
require(moment(x)==cubes(x))

# A separate Walsh evaluator on Gaussian integers. The sum for a Pauli
# is real or purely imaginary before multiplication by its phase.
def abs_sum(v, s):
 d=len(v)
 total=0
 for h,t in product(range(d),repeat=2):
  re=im=0
  for j,(a,b) in enumerate(v):
   c,e=v[j^h]
   sign=(-1)**((j&t).bit_count())
   re+=sign*(a*c+b*e)
   im+=sign*(a*e-b*c)
  require(re*im==0)
  total+=(abs(re)+abs(im))**s
 return Q(total,d)
for q in range(38):
 z=[(7,3),(2,-1)]+[((3*i+q*q+i*q)%5-2,(i*i+q+i*q*q)%5-2) for i in range(2,8)]
 if q==0:z=[(1,0),(0,0),(1,0)]+[(0,0)]*5
 if q==1:z=[(2,0),(0,0),(0,1)]+[(0,0)]*5
 if q==2:z=[(4,0),(0,0),(0,0),(0,0),(0,0),(0,0),(0,0),(0,0)]
 x=z[:2]+[(0,0)]*6
 w=[sum(a*a+b*b for a,b in z[j:j+2]) for j in range(0,8,2)]
 A=w[0]
 B=sum(w[1:])
 N=A+B
 require(A>=B)
 D=B**2-sum(t*t for t in w[1:])
 for s in (4,5,6,7,8,12):
  gap=2*(abs_sum(z,s)-abs_sum(x,s))-N**s-(A-B)**s+2*A**s
  gap+=2*(Q(2,3)-Q(B,N)**2)*D*N**(s-2)
  require(gap<=0 or gap**2 <= (4*A*B)**s)
  if q<3:require(gap>=0 and gap**2==(4*A*B)**s)
print("Verified finite example 032")
