"""AM1. Exact Bernstein coefficients for the loss under a larger projection."""
from fractions import Fraction as F
from itertools import product
from math import comb,prod
import json
if not __debug__:raise RuntimeError("Enable assertions")
def lower(t,h,j,m,first):
    u,z=t*h,t*j
    v=(F(1,2)+u)*m
    x=1-t
    L=4*t*x if first else F(1,2)
    J=x**4+6*x*x*z*z+z**4
    a=(x**3+3*x*z*z+t*(t*t-z*z))*(1-u)
    b=(3*x*x-L/2)*z*v+(3*x*(t*t-z*z)+t**3)*(F(1,2)+u)
    c=L/2*(1-x*(1-u)+(1-x*x-z*z+F(3,2)-(1-u)**2-v*v)/2)
    return (1-a-b-c-(1-J)/5)/(t if first else 1)
def inverse(deg):
    # Evaluate at (i+1)/(deg+1) to avoid t=0 after division.
    n=deg+1
    A=[[F(comb(deg,k)*(i+1)**k*(deg-i)**(deg-k),n**deg) for k in range(n)]
        +[F(i==k) for k in range(n)] for i in range(n)]
    for i in range(n):
        A[i]=[v/A[i][i] for v in A[i]]
        for j in range(n):
            if i!=j:A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    return [t[n:] for t in A]
def solve(first):
    a,b=(F(0),F(3,20)) if first else (F(3,20),F(11,50))
    deg=(3 if first else 4,2,4,2)
    points=list(product(*(range(d+1) for d in deg)))
    vals={}
    for idx in points:
        r,h,j,m=[F(i+1,d+1) for i,d in zip(idx,deg)]
        vals[idx]=lower(a+(b-a)*r,h,j,m,first)
    for k,d in enumerate(deg):
        A=inverse(d)
        vals={p:sum(A[p[k]][i]*vals[p[:k]+(i,)+p[k+1:]] for i in range(d+1)) for p in points}
    assert min(vals.values())>0
    return [len(vals),str(min(vals.values()))]
ans=[solve(True),solve(False)]
assert ans==[[180,"633/20000"],[225,"8688/1953125"]]
print(json.dumps(ans))
