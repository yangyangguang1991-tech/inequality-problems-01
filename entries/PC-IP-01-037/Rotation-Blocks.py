# SPDX-License-Identifier: MIT
"""Multiple rotations with rational sines in dimension sixteen."""
from fractions import Fraction as F
from itertools import product

def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    P=[2,6,10]
    Q=[4,7,14]
    I=range(3)
    s=[F(3,5),F(5,13),F(7,25)]
    t=[F(8,17),F(12,37),F(9,41)]
    A=[2,3,1];B=[3,2,4]
    R=range(16)
    def square(ranks,gaps):
        return sum((1*(j==0)+sum(g for k,g in zip(ranks,gaps)if j<k))**2 for j in R)
    U=square(P,A);V=square(Q,B)
    def shift(k,m,n,x):
        z=[F(int(j<k))for j in R]
        z[m]-=x*x
        z[n]+=x*x
        return z
    best=F(10)
    for undo in product([0,1,2],repeat=3):
        X=[shift(P[i],P[i]-1,P[i],s[i] if undo[i]!=1 else F(0))for i in I]
        Y=[shift(Q[i],P[i],Q[i],t[i] if undo[i]!=2 else F(0))for i in I]
        gap=F(0)
        for i,j in product(I,repeat=2):
            d=min(P[i],Q[j])-sum(a*b for a,b in zip(X[i],Y[j]))
            assert d==((s[i]*t[i])**2 if i==j and not undo[i] else 0)
            gap+=A[i]*B[j]*d
        assert gap==sum(A[i]*B[i]*(s[i]*t[i])**2 for i in I if not undo[i])
        if not gap:
            cost=2*max(sum((A[i]*s[i])**2 for i in I if undo[i]==1)/F(U),
                       sum((B[i]*t[i])**2 for i in I if undo[i]==2)/F(V))
            best=min(best,cost)
    print("All 27 overlap comparisons passed.")
    print("Squared cost of the best repair among the eight assignments:",best)
if __name__=="__main__":main()
