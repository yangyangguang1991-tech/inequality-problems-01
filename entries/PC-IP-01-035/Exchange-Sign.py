# SPDX-License-Identifier: MIT
"""A negative exchange form in dimension sixteen. Standard library, integers only."""
from itertools import product
from math import gcd
from fractions import Fraction as F

Z=[[1,0,0,-1,-1,-1,-1],
   [-1,-1,1,0,1,0,0],
   [1,1,0,0,0,1,-1],
   [1,1,-1,0,1,0,-1],
   [1,1,1,-1,-1,1,-1],
   [0,-1,-1,0,0,0,-1],
   [-1,-1,-1,1,0,0,-1],
   [0,1,0,0,1,1,1],
   [0,1,1,0,1,1,1]]
a=[0,0,-1,-1,2,2,3,0,2]
b=[-2,1,3,0,-1,3,-2,2,-3]

def dot(x,y):
    return sum(i*j for i,j in zip(x,y))
def combination(c,vectors):
    return [dot(row,c) for row in zip(*vectors)]
def parity(x,y):
    return (-1)**((x&y).bit_count())
def act(s,v):
    u,w=s
    return [parity(i^u,w)*v[i^u] for i in range(16)]
def pf(M,S):
    if not S:return 1
    return sum((-1)**(j+1)*M[S[0]][S[j]]*pf(M,S[1:j]+S[j+1:]) for j in range(1,len(S)))
def kernel(X,s):
    M=[[dot(x,act(s,y))for y in X]for x in X]
    J=list(range(7))
    v=[(-1)**i*pf(M,J[:i]+J[i+1:])for i in J]
    assert any(v) and all(dot(r,v)==0 for r in M)
    # A nonzero Pfaffian certifies rank at least six.
    u=combination(v,X)
    return [t//gcd(*u)for t in u]

def main():
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    X=[[int(i==j)for i in range(7)]+list(col) for j,col in enumerate(zip(*Z))]
    Y=[[-z for z in row]+[int(i==j)for i in range(9)]for j,row in enumerate(Z)]
    x=combination(a,Y)
    y=combination(b,Y)
    N=dot(x,x)*dot(y,y)-dot(x,y)**2
    assert N>0 and all(dot(v,w)==0 for v in X for w in (x,y))
    labels=[s for s in product(range(16),repeat=2) if parity(*s)<0]
    m=8
    coeff={s:dot(x,act(s,y))for s in labels}
    assert sum(t*t for t in coeff.values())==m*N
    z={s:kernel(X,s)for s in labels}
    u={s:act(s,z[s])for s in labels}
    scale=10**12
    high=low=0
    for s,t in product(labels,repeat=2):
        chi=parity(s[0],t[1])*parity(s[1],t[0])
        num=chi*coeff[s]*coeff[t]*dot(u[s],u[t])*dot(z[s],z[t])
        den=m*m*N*dot(z[s],z[s])*dot(z[t],z[t])
        low+=scale*num//den
        high-=(-scale*num)//den
    assert F(-49,10000)<F(low,scale)<=F(high,scale)<F(-48,10000)
    print("Skew labels with nullity one:",len(z))
    print("Squared area:",N)
    print("Exchange interval in units of 1/10^12:",low,high)
    # Direct exterior score from parallel affine planes, without the kernel test.
    def subdet(M):
        if not M:return 1
        return sum((-1)**j*c*subdet([row[:j]+row[j+1:]for row in M[1:]])for j,c in enumerate(M[0])if c)
    def orthogonal(X):
        out=[]
        for v in X:
            for w in out:
                h=dot(w,w)
                r=dot(v,w)
                v=[p*h-r*q for p,q in zip(v,w)]
                g=gcd(*v)
                v=[u//g for u in v]
            assert dot(v,v)>0
            out.append(v)
        return out
    from itertools import combinations
    V=F(0)
    for p,q in combinations(orthogonal(X),2):
        col={}
        for i,j,k,l in combinations(range(16),4):
            if i^j^k^l:continue
            direction=tuple(sorted((i^j,i^k,i^l)))
            val=subdet([[v[w]for w in (i,j,k,l)]for v in (x,y,p,q)])
            col[direction]=col.get(direction,0)+val
        V+=F(sum(t*t for t in col.values()),N*dot(p,p)*dot(q,q))
    assert 0<V<3
    print("Pair mass:",V)
if __name__=='__main__':main()
