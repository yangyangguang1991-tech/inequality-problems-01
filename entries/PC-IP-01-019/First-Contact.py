# SPDX-License-Identifier: MIT
"""Exact trace tests for a cyclic cell with field at one terminal."""
from fractions import Fraction as F

def chebyshev(n,x):
    a,b=F(1),x
    for j in range(n):
        a,b=b,2*x*b-a
    return a

def mul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

def test(h,r,s):
    # h^2 is tanh of the core edge and r^2 is tanh of the added edge.
    # Both parameters are rational squares. Conjugate the two-state transfer by
    # diag(1,i) to work only with real entries. Remove the common factor.
    a=h*h
    c=(1-s*s)/(1+s*s)
    u=2*s/(1+s*s)
    K=[[c,-r*u],[a*r*u,r*r*a*c]]
    root=h*r
    tr=(1+root**2)*c
    assert K[0][0]*K[1][1]-K[1][0]*K[0][1]==root**2
    assert (1+root**2)/(2*root)>1
    A=[[1,0],[0,1]]
    for n in range(1,18):
        A=mul(A,K)
        assert A[0][0]+A[1][1]==2*root**n*chebyshev(n,tr/(2*root))
    # In the angle parameter the normalized trace is D cos(t).
    # At c(t)=1 its derivative has square D^2-1, strictly positive.
    D=(1+root**2)/(2*root)
    assert D**2-1==((1-root**2)/(2*root))**2>0

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    count=0
    for h in (F(1,3),F(1,2),F(4,5)):
        for r in (F(2,9),F(3,5),F(7,8)):
            for s in (F(0),F(1,7),F(2,3),F(1)):
                test(h,r,s)
                count+=1
    print("Transfers",count,"trace comparisons",17*count)
